"""公共变换约定的回归检查，不依赖尚未实现的算法。"""
import json
from pathlib import Path
import unittest
import numpy as np
from common.contracts import normalized_forward, validate_affine

ROOT = Path(__file__).resolve().parents[1]


class ContractTests(unittest.TestCase):
    def test_known_translation_and_inverse_sampling(self):
        t = np.array([[1., 0., 5.], [0., 1., -3.], [0., 0., 1.]])
        validate_affine(t)
        np.testing.assert_allclose(t @ [100, 100, 1], [105, 97, 1])
        n = normalized_forward(t, (512, 512), (512, 512))
        np.testing.assert_allclose(n[:2, 2], [10 / 511, -6 / 511])
        # 输出参考点经 inverse sampling 应落回输入移动点。
        p = np.array([2 * 100 / 511 - 1, 2 * 100 / 511 - 1, 1])
        np.testing.assert_allclose(np.linalg.inv(n) @ (n @ p), p)

    def test_identity_with_different_shapes(self):
        n = normalized_forward(np.eye(3), (5, 9), (9, 17))
        np.testing.assert_allclose(n @ [1, 1, 1], [0, 0, 1])

    def test_invalid_affines(self):
        for t in [np.zeros((3, 3)), np.eye(2), np.full((3, 3), np.nan),
                  np.array([[1., 0., 0.], [0., 1., 0.], [0., 0.1, 1.]])]:
            with self.assertRaises(ValueError):
                validate_affine(t)

    def test_default_config_agrees_with_contract(self):
        c = json.loads((ROOT / "configs/default.json").read_text())
        self.assertEqual(c["geometry"]["matrix_direction"], "moving_to_reference")
        self.assertEqual(c["resnet"]["identity_parameters"], [1, 0, 0, 0, 1, 0])
        self.assertTrue(c["resnet"]["align_corners"])
        self.assertAlmostEqual(sum(c["data"]["split_ratios"].values()), 1.)
        self.assertFalse(c["mechanics"]["enabled"])
        self.assertIsNone(c["data"]["pixel_size_mm"])


if __name__ == "__main__":
    unittest.main()
