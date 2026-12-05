"""Fast structural tests for the segmented OCR pipeline; no model downloads required."""
import unittest
from PIL import Image
from tools.segmented_ocr import (
    STAGE1_THRESHOLD, STAGE2_THRESHOLD, image_variants,
    _best_candidate, crop_line, deskew_image, tesseract_available,
    _merge_seed_lines, _bbox_iou,
)


class SegmentedOCRTests(unittest.TestCase):
    def test_thresholds_are_ordered(self):
        self.assertEqual(STAGE1_THRESHOLD, 60.0)
        self.assertEqual(STAGE2_THRESHOLD, 90.0)
        self.assertLess(STAGE1_THRESHOLD, STAGE2_THRESHOLD)

    def test_preprocessing_variants(self):
        image = Image.new("RGB", (640, 240), "white")
        variants = image_variants(image)
        self.assertTrue({"original", "clahe", "denoised", "adaptive",
                         "sauvola", "sharpened", "contrast"} <= set(variants))
        self.assertTrue(all(v.size[0] >= image.size[0] for v in variants.values()))

    def test_candidate_selection_prefers_confidence(self):
        best = _best_candidate([
            {"text": "unclear", "confidence": 42.0},
            {"text": "clear transcription", "confidence": 93.0},
        ])
        self.assertEqual(best["text"], "clear transcription")

    def test_candidate_selection_rewards_exact_consensus(self):
        best = _best_candidate([
            {"text": "same text", "confidence": 80.0},
            {"text": "same text", "confidence": 78.0},
            {"text": "different", "confidence": 84.0},
        ])
        self.assertEqual(best["text"], "same text")

    def test_crop_is_bounded(self):
        image = Image.new("RGB", (100, 100), "white")
        crop = crop_line(image, [0, 0, 20, 20], pad=14)
        self.assertEqual(crop.size, (34, 34))

    def test_deskew_preserves_size(self):
        image = Image.new("RGB", (120, 80), "white")
        out = deskew_image(image)
        self.assertEqual(out.size, image.size)

    def test_tesseract_available_is_bool(self):
        self.assertIsInstance(tesseract_available(), bool)

    def test_bbox_iou_identical(self):
        box = [0, 0, 10, 10]
        self.assertAlmostEqual(_bbox_iou(box, box), 1.0, places=5)

    def test_bbox_iou_disjoint(self):
        self.assertEqual(_bbox_iou([0, 0, 5, 5], [100, 100, 105, 105]), 0.0)

    def test_merge_seed_lines_dedups(self):
        tess = [{"text": "hello", "confidence": 70.0,
                "bbox": [0, 0, 20, 20], "engine": "tesseract"}]
        rapid = [{"text": "hello", "confidence": 95.0,
                 "bbox": [2, 2, 22, 22], "engine": "rapidocr"}]
        merged = _merge_seed_lines(tess, rapid)
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["text"], "hello")

    def test_merge_seed_lines_keeps_distinct(self):
        tess = [{"text": "first", "confidence": 70.0,
                "bbox": [0, 0, 20, 20], "engine": "tesseract"}]
        rapid = [{"text": "second", "confidence": 80.0,
                 "bbox": [0, 100, 20, 120], "engine": "rapidocr"}]
        merged = _merge_seed_lines(tess, rapid)
        self.assertEqual(len(merged), 2)


if __name__ == "__main__":
    unittest.main()
