"""第一阶段公共契约。坐标、方向及字段含义见 docs/接口与数据规范.md。"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal, Mapping, Protocol

import numpy as np

Config = Mapping[str, Any]
Status = Literal["success", "failed", "not_run"]


def validate_affine(matrix: np.ndarray) -> None:
    """验证 moving→reference 的齐次仿射矩阵；拒绝奇异或非有限值。"""
    if matrix.shape != (3, 3) or not np.isfinite(matrix).all():
        raise ValueError("仿射矩阵必须为有限值 3×3 数组")
    if not np.allclose(matrix[2], [0.0, 0.0, 1.0], atol=1e-8, rtol=0):
        raise ValueError("齐次仿射矩阵最后一行必须为 [0, 0, 1]")
    if abs(float(np.linalg.det(matrix[:2, :2]))) < 1e-10:
        raise ValueError("仿射矩阵不可奇异")


def pixel_to_normalized_matrix(height: int, width: int) -> np.ndarray:
    """像素→[-1,1]；与 align_corners=True 一致。"""
    if height <= 1 or width <= 1:
        raise ValueError("归一化坐标要求高度和宽度均大于 1")
    return np.array([[2 / (width - 1), 0, -1],
                     [0, 2 / (height - 1), -1],
                     [0, 0, 1]], dtype=np.float64)


def normalized_forward(matrix: np.ndarray, moving_hw: tuple[int, int],
                       reference_hw: tuple[int, int]) -> np.ndarray:
    """N_ref @ T_moving_to_reference @ inv(N_moving)。"""
    validate_affine(matrix)
    nm = pixel_to_normalized_matrix(*moving_hw)
    nr = pixel_to_normalized_matrix(*reference_hw)
    return nr @ matrix @ np.linalg.inv(nm)


@dataclass(frozen=True)
class RegistrationSample:
    sample_id: str
    wafer_id: str
    reference: np.ndarray  # H×W, float32, [0,1]
    moving: np.ndarray  # H×W, float32, [0,1]
    ground_truth: np.ndarray | None = None  # 像素坐标下 moving→reference
    valid_mask: np.ndarray | None = None  # 参考帧 H×W, bool；真实重叠有效区
    landmarks_moving_xy: np.ndarray | None = None  # K×2, float64
    landmarks_reference_xy: np.ndarray | None = None  # K×2, float64，与 moving 一一对应
    pixel_size_mm: float | None = None  # 未标定时必须为 None


@dataclass(frozen=True)
class RegistrationResult:
    matrix: np.ndarray  # 像素坐标下 moving→reference, 3×3
    status: Status
    elapsed_ms: float
    score: float | None = None
    message: str = ""


class GeometryGenerator(Protocol):
    def generate(self, *, seed: int, config: Config) -> RegistrationSample: ...


class DatasetReader(Protocol):
    def load(self, manifest_path: str, split: str, config: Config) -> list[RegistrationSample]: ...


class InitialEstimator(Protocol):
    def predict(self, sample: RegistrationSample, config: Config) -> RegistrationResult: ...


class Refiner(Protocol):
    def refine(self, sample: RegistrationSample, initial: RegistrationResult,
               config: Config) -> RegistrationResult: ...


class Corrector(Protocol):
    def warp(self, sample: RegistrationSample, result: RegistrationResult,
             config: Config) -> tuple[np.ndarray, np.ndarray]:
        """返回参考帧校正图像 float32 H×W 和有效区域 bool H×W。"""
        ...


class Evaluator(Protocol):
    def evaluate(self, sample: RegistrationSample, result: RegistrationResult,
                 corrected: np.ndarray, valid_mask: np.ndarray,
                 config: Config) -> Mapping[str, float | None]: ...
