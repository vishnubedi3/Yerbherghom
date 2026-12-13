#!/usr/bin/env python3
"""Column-aware reading order for stored OCR line boxes.

This module is the single implementation used by
`tools/recovery_readorder.py` and `tools/recovery_verify_addresses.py`, so the
two tools cannot drift apart.

It changes only the order of stored lines and the association of a bare number
box with its text line. It does not re-OCR, and it does not change any text.

Failure modes measured on the six inspected pages of 2026-12-13:

1. A page-wide box (header, section divider, footer rule) has a wide x-interval
   that overlaps both columns. Interval clustering then put the two columns in
   one cluster, and a left-column number could pair with right-column text.
   Fix: a box wider than `WIDE_RATIO` of the page is attached to the column it
   overlaps most, and it does not join columns together.
2. A number whose text wrapped to the next line had no same-row text box, so
   the number was dropped from the run. Fix: after the same-row pass, a number
   pairs with the next unassigned text box below it in the same column, within
   a small vertical window.
3. A number box was dropped when another number with the same text had already
   been paired (the check compared number strings, not boxes). Fix: pairing is
   tracked by box identity.
"""
import re

BARE_NUMBER = re.compile(
    r"^\(?\s*(\d{1,2}|[ivxlcdm]{1,5}|[a-h])\s*[.)]?$", re.I)

# A box at least this wide, relative to the page, is a page-level line
# (header, section rule, footer). It must not merge separate columns.
WIDE_RATIO = 0.45

# Maximum vertical gap, in number-box heights, for a wrapped-text pairing.
WRAP_WINDOW = 2.2

# Maximum horizontal offset right of the number, as a fraction of the column
# width, for a wrapped-text pairing. A wrapped body starts near the number.
WRAP_X_FRACTION = 0.30


def load_boxes(lines):
    return [l for l in lines if l.get("bbox") and l.get("text", "").strip()]


def is_bare_number(text):
    return bool(BARE_NUMBER.match(text.strip()))


def _number_anchors(boxes, width):
    """Column anchors from the x positions of bare number boxes.

    Question numbers sit at the start of each column, so their x positions
    mark the columns more reliably than the full text width does: a long
    left-column line can reach towards the right column and confuse a gutter
    search. Returns a sorted list of anchor x values, or None.
    """
    xs = sorted(b["bbox"][0] for b in boxes if is_bare_number(b["text"]))
    if len(xs) < 4:
        return None
    gap = max(30.0, width * 0.08)
    groups = [[xs[0]]]
    for x in xs[1:]:
        if x - groups[-1][-1] <= gap:
            groups[-1].append(x)
        else:
            groups.append([x])
    groups = [g for g in groups if len(g) >= 3]
    if not groups:
        return None
    anchors = [_median(g) for g in groups]
    return anchors


def _gutter(narrow, width):
    """Find a vertical white band that separates two columns, or None.

    A layout has a gutter when a vertical line exists that few boxes cross
    and that has several boxes on each side. Left-column text lines that reach
    towards the right column are the reason interval clustering merged both
    columns; this measure excludes them from the split decision.
    """
    if len(narrow) < 6:
        return None
    lo, hi = int(width * 0.25), int(width * 0.75)
    step = max(2, int(width * 0.005))
    allowed = max(1, int(len(narrow) * 0.10))
    best = None
    for x in range(lo, hi + 1, step):
        crossing = sum(1 for b in narrow if b["bbox"][0] < x < b["bbox"][2])
        left = sum(1 for b in narrow if b["bbox"][2] <= x)
        right = sum(1 for b in narrow if b["bbox"][0] >= x)
        if left < 3 or right < 3 or crossing > allowed:
            continue
        score = crossing
        if best is None or score < best[0]:
            best = (score, x)
    return None if best is None else best[1]


def x_clusters(boxes, page_width=None, wide_ratio=WIDE_RATIO):
    """Group boxes into column clusters.

    A vertical gutter decides the split (see `_gutter`). Page-wide boxes are
    attached to the column they overlap most and never join two columns.
    Returns a list of clusters, ordered by left edge.
    """
    if not boxes:
        return []
    width = page_width or max(b["bbox"][2] for b in boxes)
    wide_limit = width * wide_ratio
    wide = [b for b in boxes if (b["bbox"][2] - b["bbox"][0]) >= wide_limit]
    narrow = [b for b in boxes if (b["bbox"][2] - b["bbox"][0]) < wide_limit]

    anchors = _number_anchors(narrow, width)
    if anchors and len(anchors) > 1:
        clusters = [[] for _ in anchors]
        for b in narrow:
            x0 = b["bbox"][0]
            idx = min(range(len(anchors)), key=lambda i: abs(anchors[i] - x0))
            clusters[idx].append(b)
    else:
        gutter = _gutter(narrow, width)
        if gutter is None:
            clusters = [list(narrow)] if narrow else []
        else:
            left = [b for b in narrow if b["bbox"][2] <= gutter]
            crossed = [b for b in narrow if b["bbox"][0] < gutter < b["bbox"][2]]
            right = [b for b in narrow if b["bbox"][0] >= gutter]
            # A box that crosses the gutter follows the side where it starts.
            for b in crossed:
                (left if b["bbox"][0] < gutter else right).append(b)
            clusters = [c for c in (left, right) if c]
    for b in wide:
        if not clusters:
            clusters.append([b])
            continue
        best, best_overlap = 0, -1.0
        for i, c in enumerate(clusters):
            left = min(x["bbox"][0] for x in c)
            right = max(x["bbox"][2] for x in c)
            overlap = min(right, b["bbox"][2]) - max(left, b["bbox"][0])
            if overlap > best_overlap:
                best, best_overlap = i, overlap
        clusters[best].append(b)
    clusters.sort(key=lambda c: min(x["bbox"][0] for x in c))
    return clusters


def y_center(box):
    return (box["bbox"][1] + box["bbox"][3]) / 2.0


def _height(box):
    return max(1.0, box["bbox"][3] - box["bbox"][1])


def merge_numbers(cluster):
    """Return [(text, bbox)] rows for one column, number paired to its text.

    Pass 1 pairs a number with the text box on the same row, at or right of
    the number. Pass 2 pairs a still-unpaired number with the next unassigned
    text box below it in the same column (wrapped question text). Pass 3 emits
    numbers that stayed alone. No text is altered or added.
    """
    numbers = [b for b in cluster if is_bare_number(b["text"])]
    texts = [b for b in cluster if not is_bare_number(b["text"])]
    if not numbers:
        rows = [(t["bbox"][1], t["bbox"][0], t["text"].strip(), list(t["bbox"]))
                for t in texts]
        rows.sort(key=lambda r: (r[0], r[1]))
        return [(r[2], r[3]) for r in rows]

    col_left = min(b["bbox"][0] for b in cluster)
    col_right = max(b["bbox"][2] for b in cluster)
    col_width = max(1.0, col_right - col_left)
    wrap_dx = col_width * WRAP_X_FRACTION

    pair = {}         # text index -> number index
    used_numbers = set()

    # Pass 1: same row.
    for ni, num in enumerate(numbers):
        ny, nh = y_center(num), _height(num)
        best, best_dy = None, None
        for ti, t in enumerate(texts):
            if ti in pair:
                continue
            ty, th = y_center(t), _height(t)
            dy = abs(ty - ny)
            if dy > max(nh, th) * 0.75:
                continue
            if t["bbox"][0] < num["bbox"][0] - 4:
                continue
            if best_dy is None or dy < best_dy:
                best, best_dy = ti, dy
        if best is None:
            continue
        head = texts[best]["text"].strip().split()
        if head and is_bare_number(head[0]):
            continue  # the text already carries its number; do not double it
        pair[best] = ni
        used_numbers.add(ni)

    # Pass 2: wrapped text below an unpaired number.
    for ni, num in enumerate(numbers):
        if ni in used_numbers:
            continue
        ny, nh = y_center(num), _height(num)
        best, best_dy = None, None
        for ti, t in enumerate(texts):
            if ti in pair:
                continue
            ty = y_center(t)
            dy = ty - ny
            if dy <= 0 or dy > nh * WRAP_WINDOW:
                continue
            if t["bbox"][0] < num["bbox"][0] - 4:
                continue
            if t["bbox"][0] > num["bbox"][0] + wrap_dx:
                continue
            if best_dy is None or dy < best_dy:
                best, best_dy = ti, dy
        if best is None:
            continue
        pair[best] = ni
        used_numbers.add(ni)

    rows = []
    for ti, t in enumerate(texts):
        text = t["text"].strip()
        bbox = list(t["bbox"])
        if ti in pair:
            num = numbers[pair[ti]]
            text = num["text"].strip() + " " + text
            nb = num["bbox"]
            bbox = [min(nb[0], bbox[0]), min(nb[1], bbox[1]),
                    max(nb[2], bbox[2]), max(nb[3], bbox[3])]
        rows.append((t["bbox"][1], t["bbox"][0], text, bbox))
    for ni, num in enumerate(numbers):
        if ni in used_numbers:
            continue
        rows.append((num["bbox"][1], num["bbox"][0], num["text"].strip(),
                     list(num["bbox"])))
    rows.sort(key=lambda r: (r[0], r[1]))
    return [(r[2], r[3]) for r in rows]


def _median(values):
    values = sorted(values)
    if not values:
        return 1.0
    mid = len(values) // 2
    if len(values) % 2:
        return float(values[mid])
    return (values[mid - 1] + values[mid]) / 2.0


def reading_order(lines):
    """Return ([(text, bbox)], number_of_columns) in reading order.

    A two-column worksheet is often split into sections: the left column holds
    questions 1-5, the right column 6-10, then the next section starts below
    both. Reading each column top to bottom would give 1,2,3,4,5,11,12,...
    So rows are grouped into horizontal bands first and a band is read left to
    right. A single-column page keeps its plain top-to-bottom order.
    """
    boxes = load_boxes(lines)
    if not boxes:
        return [], 0
    width = max(b["bbox"][2] for b in boxes)
    clusters = x_clusters(boxes, page_width=width)
    entries = []  # (cluster index, text, bbox)
    for ci, cluster in enumerate(clusters):
        for text, bbox in merge_numbers(cluster):
            entries.append((ci, text, bbox))
    if len(clusters) <= 1:
        entries.sort(key=lambda e: (e[2][1], e[2][0]))
        return [(t, b) for _, t, b in entries], max(1, len(clusters))

    entries.sort(key=lambda e: e[2][1])
    tops = [e[2][1] for e in entries]
    diffs = [b - a for a, b in zip(tops, tops[1:]) if b - a > 0]
    # A typical line pitch separates rows inside a band. A section gap is much
    # larger than that pitch, so split at 2.2 times the median pitch.
    band_gap = max(24.0, _median(diffs) * 2.2)
    bands = [[entries[0]]]
    prev_y = tops[0]
    for e in entries[1:]:
        if e[2][1] - prev_y <= band_gap:
            bands[-1].append(e)
        else:
            bands.append([e])
        prev_y = e[2][1]
    ordered = []
    for band in bands:
        band.sort(key=lambda e: (e[0], e[2][1], e[2][0]))
        ordered.extend((t, b) for _, t, b in band)
    return ordered, len(clusters)


def cluster_boxes(lines):
    """Return clusters as lists of raw boxes (used by layout checks)."""
    boxes = load_boxes(lines)
    if not boxes:
        return []
    width = max(b["bbox"][2] for b in boxes)
    return x_clusters(boxes, page_width=width)
