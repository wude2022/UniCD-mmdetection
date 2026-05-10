import pytest

pytest.importorskip('mmengine')
from mmengine.config import Config


def test_atss_anti_uav_thermal_config_can_be_loaded():
    cfg = Config.fromfile('configs/atss/atss_r50_fpn_1x_anti_uav_thermal.py')

    assert cfg.model.bbox_head.num_classes == 1
    assert cfg.train_dataloader.dataset.data_root == 'data/anti_uav_thermal/'
    assert cfg.val_dataloader.dataset.ann_file == 'annotations/val.json'
