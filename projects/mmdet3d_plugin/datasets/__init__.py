import warnings

from .nuscenes_dataset import CustomNuScenesDataset
from .builder import custom_build_dataset

# Argoverse2 plugin depends on `av2`; optional so nuScenes-only runs work when
# av2 is missing or incompatible (e.g. av2>=0.3 needs Python>=3.9).
try:
    from .argoverse2_dataset_t import Argoverse2DatasetT  # noqa: F401
except Exception as exc:  # ImportError, TypeError from av2/py version skew, etc.
    Argoverse2DatasetT = None
    warnings.warn(
        'Argoverse2 dataset extensions were not loaded (%s). '
        'nuScenes training is unaffected; for AV2 use Python>=3.9 with a '
        'recent av2, or pip install "av2<0.3" on Python 3.8.' % exc)

__all__ = [
    'CustomNuScenesDataset'
]
