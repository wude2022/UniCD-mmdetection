from mmengine.config import Config
cfg = Config.fromfile(r'd:/workspace/PythonWorkSpace/UniCD-mmdetection/configs/atss/atss_r50_fpn_1x_anti_uav_thermal.py')
print('num_classes=', cfg.model.bbox_head.num_classes)
print('val_ann=', cfg.val_evaluator.ann_file)
print('val_loader_ann=', cfg.val_dataloader.dataset.ann_file)
print('train_loader_ann=', cfg.train_dataloader.dataset.ann_file)
print('data_root=', cfg.data_root)
