_base_ = ['./atss_r50_fpn_1x_coco.py', '../_base_/datasets/anti_uav_thermal.py']

dataset_type = _base_.anti_uav_dataset_type
data_root = _base_.anti_uav_data_root
backend_args = _base_.anti_uav_backend_args
metainfo = _base_.anti_uav_metainfo
train_pipeline = _base_.anti_uav_train_pipeline
test_pipeline = _base_.anti_uav_test_pipeline
train_dataloader = _base_.anti_uav_train_dataloader
val_dataloader = _base_.anti_uav_val_dataloader
test_dataloader = _base_.anti_uav_test_dataloader
val_evaluator = _base_.anti_uav_val_evaluator
test_evaluator = _base_.anti_uav_test_evaluator

model = dict(bbox_head=dict(num_classes=2))