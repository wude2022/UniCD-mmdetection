# dataset settings for Anti-UAV thermal merged split
anti_uav_dataset_type = 'CocoDataset'
anti_uav_data_root = 'data/anti-uav-personal/thermal_merged/'

anti_uav_backend_args = None

anti_uav_class_name = ('bird', 'drone')
anti_uav_metainfo = dict(classes=anti_uav_class_name)

anti_uav_train_pipeline = [
    dict(type='LoadImageFromFile', backend_args=anti_uav_backend_args),
    dict(type='LoadAnnotations', with_bbox=True),
    dict(type='Resize', scale=(1333, 800), keep_ratio=True),
    dict(type='RandomFlip', prob=0.5),
    dict(type='PackDetInputs')
]
anti_uav_test_pipeline = [
    dict(type='LoadImageFromFile', backend_args=anti_uav_backend_args),
    dict(type='Resize', scale=(1333, 800), keep_ratio=True),
    dict(type='LoadAnnotations', with_bbox=True),
    dict(
        type='PackDetInputs',
        meta_keys=('img_id', 'img_path', 'ori_shape', 'img_shape',
                   'scale_factor'))
]

anti_uav_train_dataloader = dict(
    batch_size=2,
    num_workers=2,
    persistent_workers=True,
    sampler=dict(type='DefaultSampler', shuffle=True),
    batch_sampler=dict(type='AspectRatioBatchSampler'),
    dataset=dict(
        type=anti_uav_dataset_type,
        data_root=anti_uav_data_root,
        metainfo=anti_uav_metainfo,
        ann_file='annotations/instances_train.json',
        data_prefix=dict(img='train/thermal/'),
        filter_cfg=dict(filter_empty_gt=True, min_size=32),
        pipeline=anti_uav_train_pipeline,
        backend_args=anti_uav_backend_args))

anti_uav_val_dataloader = dict(
    batch_size=1,
    num_workers=2,
    persistent_workers=True,
    drop_last=False,
    sampler=dict(type='DefaultSampler', shuffle=False),
    dataset=dict(
        type=anti_uav_dataset_type,
        data_root=anti_uav_data_root,
        metainfo=anti_uav_metainfo,
        ann_file='annotations/instances_test.json',
        data_prefix=dict(img='test/thermal/'),
        test_mode=True,
        pipeline=anti_uav_test_pipeline,
        backend_args=anti_uav_backend_args))
anti_uav_test_dataloader = anti_uav_val_dataloader

# Provide canonical names expected by configs
train_dataloader = anti_uav_train_dataloader
val_dataloader = anti_uav_val_dataloader
test_dataloader = anti_uav_test_dataloader

anti_uav_val_evaluator = dict(
    type='CocoMetric',
    ann_file=anti_uav_data_root + 'annotations/instances_test.json',
    metric='bbox',
    format_only=False,
    backend_args=anti_uav_backend_args)
val_evaluator = anti_uav_val_evaluator
test_evaluator = anti_uav_val_evaluator

# also expose dataset_type/data_root/backend_args to _base_ default names
dataset_type = anti_uav_dataset_type
data_root = anti_uav_data_root
backend_args = anti_uav_backend_args
metainfo = anti_uav_metainfo
train_pipeline = anti_uav_train_pipeline
test_pipeline = anti_uav_test_pipeline