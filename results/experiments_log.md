## E4_latency run 1 (2026-11-30 22:32)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: E4_latency_run1_tracking.csv, E4_latency_run1_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 8.3 ms, P95 11.0 ms
- Rendering: mean 119.5 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.49 cm, y 1.33 cm, z 0.88 cm

experiment_config.json:
```json
{
    "experiment": "E4_latency",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## E4_latency run 2 (2026-11-30 22:34)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: E4_latency_run2_tracking.csv, E4_latency_run2_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 8.4 ms, P95 11.3 ms
- Rendering: mean 119.7 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.20 cm, y 0.52 cm, z 0.96 cm

experiment_config.json:
```json
{
    "experiment": "E4_latency",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## E4_latency run 3 (2026-11-30 22:44)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: E4_latency_run3_tracking.csv, E4_latency_run3_render.csv
- Tracking: 888 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 8.4 ms, P95 11.0 ms
- Rendering: mean 119.7 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.99 cm, y 0.27 cm, z 0.75 cm

experiment_config.json:
```json
{
    "experiment": "E4_latency",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## E4_latency run 4 (2026-11-30 22:45)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: E4_latency_run4_tracking.csv, E4_latency_run4_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 8.4 ms, P95 11.1 ms
- Rendering: mean 119.2 FPS, P95 frame time 8.9 ms, 0.2 % frames > 16.7 ms
- Jitter (raw, SD): x 0.86 cm, y 0.25 cm, z 0.67 cm

experiment_config.json:
```json
{
    "experiment": "E4_latency",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## E4_latency run 5 (2026-11-30 22:46)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: E4_latency_run5_tracking.csv, E4_latency_run5_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 8.5 ms, P95 11.2 ms
- Rendering: mean 119.8 FPS, P95 frame time 9.0 ms, 0.1 % frames > 16.7 ms
- Jitter (raw, SD): x 0.79 cm, y 0.54 cm, z 0.66 cm

experiment_config.json:
```json
{
    "experiment": "E4_latency",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## E4_latency run 6 (2026-11-30 22:47)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: E4_latency_run6_tracking.csv, E4_latency_run6_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 9.8 ms, P95 13.8 ms
- Rendering: mean 119.8 FPS, P95 frame time 8.9 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.10 cm, y 0.22 cm, z 0.61 cm

experiment_config.json:
```json
{
    "experiment": "E4_latency",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## E4_latency run 7 (2026-11-30 22:51)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: E4_latency_run7_tracking.csv, E4_latency_run7_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 9.8 ms, P95 14.5 ms
- Rendering: mean 119.8 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.81 cm, y 0.24 cm, z 0.73 cm

experiment_config.json:
```json
{
    "experiment": "E4_latency",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 1 (2026-11-30 23:02)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run1_tracking.csv, smoothing_raw_run1_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 8.3 ms, P95 11.0 ms
- Rendering: mean 119.8 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.31 cm, y 0.26 cm, z 0.63 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_exponential run 1 (2026-11-30 23:02)

- Duration: 30 s (+10 s warm-up), smoothing: Exponential
- Files: smoothing_exponential_run1_tracking.csv, smoothing_exponential_run1_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 8.3 ms, P95 11.1 ms
- Rendering: mean 119.2 FPS, P95 frame time 9.0 ms, 0.1 % frames > 16.7 ms
- Jitter (raw, SD): x 0.88 cm, y 1.07 cm, z 0.50 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_adaptive_exponential run 1 (2026-11-30 23:03)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: smoothing_adaptive_exponential_run1_tracking.csv, smoothing_adaptive_exponential_run1_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 9.1 ms, P95 13.8 ms
- Rendering: mean 119.1 FPS, P95 frame time 9.0 ms, 0.1 % frames > 16.7 ms
- Jitter (raw, SD): x 0.37 cm, y 0.37 cm, z 0.60 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_adaptive_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_moving_average run 1 (2026-11-30 23:04)

- Duration: 30 s (+10 s warm-up), smoothing: Moving average
- Files: smoothing_moving_average_run1_tracking.csv, smoothing_moving_average_run1_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.7 ms
- Rendering: mean 118.6 FPS, P95 frame time 9.1 ms, 0.3 % frames > 16.7 ms
- Jitter (raw, SD): x 1.16 cm, y 0.43 cm, z 0.88 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_moving_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "moving_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_weighted_average run 1 (2026-11-30 23:04)

- Duration: 30 s (+10 s warm-up), smoothing: Weighted moving average
- Files: smoothing_weighted_average_run1_tracking.csv, smoothing_weighted_average_run1_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.4 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.43 cm, y 0.30 cm, z 0.70 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_weighted_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "weighted_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_butterworth run 1 (2026-11-30 23:05)

- Duration: 30 s (+10 s warm-up), smoothing: Butterworth
- Files: smoothing_butterworth_run1_tracking.csv, smoothing_butterworth_run1_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.5 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.47 cm, y 0.29 cm, z 0.68 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_butterworth",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "butterworth",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_savitzky_golay run 1 (2026-11-30 23:06)

- Duration: 30 s (+10 s warm-up), smoothing: Causal Savitzky-Golay
- Files: smoothing_savitzky_golay_run1_tracking.csv, smoothing_savitzky_golay_run1_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.4 ms, P95 13.7 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.26 cm, y 0.42 cm, z 0.60 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_savitzky_golay",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "savitzky_golay",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 2 (2026-11-30 23:06)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run2_tracking.csv, smoothing_raw_run2_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.5 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.83 cm, y 0.53 cm, z 0.62 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_exponential run 2 (2026-11-30 23:07)

- Duration: 30 s (+10 s warm-up), smoothing: Exponential
- Files: smoothing_exponential_run2_tracking.csv, smoothing_exponential_run2_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.6 ms
- Rendering: mean 120.0 FPS, P95 frame time 8.9 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.39 cm, y 0.33 cm, z 0.64 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_adaptive_exponential run 2 (2026-11-30 23:08)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: smoothing_adaptive_exponential_run2_tracking.csv, smoothing_adaptive_exponential_run2_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.7 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.93 cm, y 0.56 cm, z 1.00 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_adaptive_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_moving_average run 2 (2026-11-30 23:09)

- Duration: 30 s (+10 s warm-up), smoothing: Moving average
- Files: smoothing_moving_average_run2_tracking.csv, smoothing_moving_average_run2_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.9 ms
- Rendering: mean 119.9 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.20 cm, y 0.27 cm, z 0.57 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_moving_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "moving_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_weighted_average run 2 (2026-11-30 23:09)

- Duration: 30 s (+10 s warm-up), smoothing: Weighted moving average
- Files: smoothing_weighted_average_run2_tracking.csv, smoothing_weighted_average_run2_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.6 ms, P95 13.5 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.06 cm, y 0.81 cm, z 0.79 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_weighted_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "weighted_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_butterworth run 2 (2026-11-30 23:10)

- Duration: 30 s (+10 s warm-up), smoothing: Butterworth
- Files: smoothing_butterworth_run2_tracking.csv, smoothing_butterworth_run2_render.csv
- Tracking: 888 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.7 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.70 cm, y 0.62 cm, z 1.16 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_butterworth",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "butterworth",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_savitzky_golay run 2 (2026-11-30 23:11)

- Duration: 30 s (+10 s warm-up), smoothing: Causal Savitzky-Golay
- Files: smoothing_savitzky_golay_run2_tracking.csv, smoothing_savitzky_golay_run2_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.6 ms
- Rendering: mean 119.9 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.11 cm, y 0.40 cm, z 1.07 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_savitzky_golay",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "savitzky_golay",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 3 (2026-11-30 23:11)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run3_tracking.csv, smoothing_raw_run3_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.7 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 2.03 cm, y 0.58 cm, z 1.31 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_exponential run 3 (2026-11-30 23:12)

- Duration: 30 s (+10 s warm-up), smoothing: Exponential
- Files: smoothing_exponential_run3_tracking.csv, smoothing_exponential_run3_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.6 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.59 cm, y 0.28 cm, z 0.60 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_adaptive_exponential run 3 (2026-11-30 23:13)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: smoothing_adaptive_exponential_run3_tracking.csv, smoothing_adaptive_exponential_run3_render.csv
- Tracking: 888 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.5 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.07 cm, y 0.29 cm, z 0.62 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_adaptive_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_moving_average run 3 (2026-11-30 23:13)

- Duration: 30 s (+10 s warm-up), smoothing: Moving average
- Files: smoothing_moving_average_run3_tracking.csv, smoothing_moving_average_run3_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.6 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.96 cm, y 0.64 cm, z 1.22 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_moving_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "moving_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_weighted_average run 3 (2026-11-30 23:14)

- Duration: 30 s (+10 s warm-up), smoothing: Weighted moving average
- Files: smoothing_weighted_average_run3_tracking.csv, smoothing_weighted_average_run3_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.6 ms
- Rendering: mean 119.3 FPS, P95 frame time 8.9 ms, 0.1 % frames > 16.7 ms
- Jitter (raw, SD): x 0.58 cm, y 0.29 cm, z 0.55 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_weighted_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "weighted_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_butterworth run 3 (2026-11-30 23:15)

- Duration: 30 s (+10 s warm-up), smoothing: Butterworth
- Files: smoothing_butterworth_run3_tracking.csv, smoothing_butterworth_run3_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 14.0 ms
- Rendering: mean 119.7 FPS, P95 frame time 9.0 ms, 0.1 % frames > 16.7 ms
- Jitter (raw, SD): x 1.80 cm, y 0.40 cm, z 1.03 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_butterworth",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "butterworth",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_savitzky_golay run 3 (2026-11-30 23:15)

- Duration: 30 s (+10 s warm-up), smoothing: Causal Savitzky-Golay
- Files: smoothing_savitzky_golay_run3_tracking.csv, smoothing_savitzky_golay_run3_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 14.1 ms
- Rendering: mean 119.0 FPS, P95 frame time 9.0 ms, 0.3 % frames > 16.7 ms
- Jitter (raw, SD): x 0.07 cm, y 0.24 cm, z 0.59 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_savitzky_golay",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "savitzky_golay",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 4 (2026-11-30 23:16)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run4_tracking.csv, smoothing_raw_run4_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.9 ms, P95 13.7 ms
- Rendering: mean 118.9 FPS, P95 frame time 9.0 ms, 0.2 % frames > 16.7 ms
- Jitter (raw, SD): x 1.71 cm, y 0.41 cm, z 2.35 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_exponential run 4 (2026-11-30 23:17)

- Duration: 30 s (+10 s warm-up), smoothing: Exponential
- Files: smoothing_exponential_run4_tracking.csv, smoothing_exponential_run4_render.csv
- Tracking: 890 frames, 0.0 % lost, 29.7 Hz
- Tracking latency: median 10.8 ms, P95 13.6 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.1 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.27 cm, y 0.32 cm, z 1.25 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_adaptive_exponential run 4 (2026-11-30 23:18)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: smoothing_adaptive_exponential_run4_tracking.csv, smoothing_adaptive_exponential_run4_render.csv
- Tracking: 888 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 11.1 ms, P95 14.5 ms
- Rendering: mean 114.8 FPS, P95 frame time 9.4 ms, 2.1 % frames > 16.7 ms
- Jitter (raw, SD): x 1.22 cm, y 0.47 cm, z 1.12 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_adaptive_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_moving_average run 4 (2026-11-30 23:18)

- Duration: 30 s (+10 s warm-up), smoothing: Moving average
- Files: smoothing_moving_average_run4_tracking.csv, smoothing_moving_average_run4_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.7 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.67 cm, y 3.13 cm, z 2.74 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_moving_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "moving_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_weighted_average run 4 (2026-11-30 23:19)

- Duration: 30 s (+10 s warm-up), smoothing: Weighted moving average
- Files: smoothing_weighted_average_run4_tracking.csv, smoothing_weighted_average_run4_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 11.2 ms, P95 14.6 ms
- Rendering: mean 114.4 FPS, P95 frame time 9.4 ms, 2.1 % frames > 16.7 ms
- Jitter (raw, SD): x 0.24 cm, y 0.29 cm, z 0.58 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_weighted_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "weighted_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_butterworth run 4 (2026-11-30 23:20)

- Duration: 30 s (+10 s warm-up), smoothing: Butterworth
- Files: smoothing_butterworth_run4_tracking.csv, smoothing_butterworth_run4_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.4 ms, P95 13.8 ms
- Rendering: mean 119.7 FPS, P95 frame time 9.0 ms, 0.1 % frames > 16.7 ms
- Jitter (raw, SD): x 0.26 cm, y 0.30 cm, z 0.77 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_butterworth",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "butterworth",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_savitzky_golay run 4 (2026-11-30 23:20)

- Duration: 30 s (+10 s warm-up), smoothing: Causal Savitzky-Golay
- Files: smoothing_savitzky_golay_run4_tracking.csv, smoothing_savitzky_golay_run4_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.7 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.35 cm, y 0.31 cm, z 0.78 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_savitzky_golay",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "savitzky_golay",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 5 (2026-11-30 23:21)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run5_tracking.csv, smoothing_raw_run5_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.4 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.1 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.59 cm, y 0.34 cm, z 0.93 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_exponential run 5 (2026-11-30 23:22)

- Duration: 30 s (+10 s warm-up), smoothing: Exponential
- Files: smoothing_exponential_run5_tracking.csv, smoothing_exponential_run5_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.5 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 2.24 cm, y 1.34 cm, z 2.06 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_adaptive_exponential run 5 (2026-11-30 23:22)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: smoothing_adaptive_exponential_run5_tracking.csv, smoothing_adaptive_exponential_run5_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.9 ms, P95 13.6 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.83 cm, y 0.67 cm, z 1.21 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_adaptive_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_moving_average run 5 (2026-11-30 23:23)

- Duration: 30 s (+10 s warm-up), smoothing: Moving average
- Files: smoothing_moving_average_run5_tracking.csv, smoothing_moving_average_run5_render.csv
- Tracking: 888 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.9 ms, P95 13.7 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.55 cm, y 0.32 cm, z 0.65 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_moving_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "moving_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_weighted_average run 5 (2026-11-30 23:24)

- Duration: 30 s (+10 s warm-up), smoothing: Weighted moving average
- Files: smoothing_weighted_average_run5_tracking.csv, smoothing_weighted_average_run5_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.9 ms, P95 13.6 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.1 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.62 cm, y 0.50 cm, z 1.15 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_weighted_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "weighted_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_butterworth run 5 (2026-11-30 23:25)

- Duration: 30 s (+10 s warm-up), smoothing: Butterworth
- Files: smoothing_butterworth_run5_tracking.csv, smoothing_butterworth_run5_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.9 ms, P95 14.3 ms
- Rendering: mean 118.2 FPS, P95 frame time 9.1 ms, 0.6 % frames > 16.7 ms
- Jitter (raw, SD): x 0.72 cm, y 0.60 cm, z 0.87 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_butterworth",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "butterworth",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_savitzky_golay run 5 (2026-11-30 23:25)

- Duration: 30 s (+10 s warm-up), smoothing: Causal Savitzky-Golay
- Files: smoothing_savitzky_golay_run5_tracking.csv, smoothing_savitzky_golay_run5_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.5 ms, P95 13.5 ms
- Rendering: mean 120.0 FPS, P95 frame time 8.9 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.79 cm, y 0.26 cm, z 0.50 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_savitzky_golay",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "savitzky_golay",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 6 (2026-11-30 23:26)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run6_tracking.csv, smoothing_raw_run6_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 11.8 ms, P95 14.6 ms
- Rendering: mean 114.0 FPS, P95 frame time 9.4 ms, 1.8 % frames > 16.7 ms
- Jitter (raw, SD): x 0.88 cm, y 0.46 cm, z 0.86 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_exponential run 6 (2026-11-30 23:27)

- Duration: 30 s (+10 s warm-up), smoothing: Exponential
- Files: smoothing_exponential_run6_tracking.csv, smoothing_exponential_run6_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 14.1 ms
- Rendering: mean 115.8 FPS, P95 frame time 9.2 ms, 1.3 % frames > 16.7 ms
- Jitter (raw, SD): x 0.73 cm, y 0.31 cm, z 0.56 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_adaptive_exponential run 6 (2026-11-30 23:27)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: smoothing_adaptive_exponential_run6_tracking.csv, smoothing_adaptive_exponential_run6_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 11.6 ms, P95 14.9 ms
- Rendering: mean 112.7 FPS, P95 frame time 14.6 ms, 3.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.67 cm, y 0.42 cm, z 0.87 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_adaptive_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_moving_average run 6 (2026-11-30 23:28)

- Duration: 30 s (+10 s warm-up), smoothing: Moving average
- Files: smoothing_moving_average_run6_tracking.csv, smoothing_moving_average_run6_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 11.1 ms, P95 14.6 ms
- Rendering: mean 110.8 FPS, P95 frame time 16.2 ms, 3.9 % frames > 16.7 ms
- Jitter (raw, SD): x 0.44 cm, y 0.31 cm, z 0.81 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_moving_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "moving_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_weighted_average run 6 (2026-11-30 23:29)

- Duration: 30 s (+10 s warm-up), smoothing: Weighted moving average
- Files: smoothing_weighted_average_run6_tracking.csv, smoothing_weighted_average_run6_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 11.7 ms, P95 14.6 ms
- Rendering: mean 109.0 FPS, P95 frame time 16.6 ms, 4.8 % frames > 16.7 ms
- Jitter (raw, SD): x 1.54 cm, y 0.86 cm, z 1.27 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_weighted_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "weighted_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_butterworth run 6 (2026-11-30 23:29)

- Duration: 30 s (+10 s warm-up), smoothing: Butterworth
- Files: smoothing_butterworth_run6_tracking.csv, smoothing_butterworth_run6_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.5 ms
- Rendering: mean 116.6 FPS, P95 frame time 9.3 ms, 1.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.30 cm, y 0.48 cm, z 1.11 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_butterworth",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "butterworth",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_savitzky_golay run 6 (2026-11-30 23:30)

- Duration: 30 s (+10 s warm-up), smoothing: Causal Savitzky-Golay
- Files: smoothing_savitzky_golay_run6_tracking.csv, smoothing_savitzky_golay_run6_render.csv
- Tracking: 888 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 11.7 ms, P95 14.3 ms
- Rendering: mean 111.4 FPS, P95 frame time 15.8 ms, 3.4 % frames > 16.7 ms
- Jitter (raw, SD): x 1.21 cm, y 0.52 cm, z 1.09 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_savitzky_golay",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "savitzky_golay",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 7 (2026-11-30 23:31)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run7_tracking.csv, smoothing_raw_run7_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.9 ms, P95 13.8 ms
- Rendering: mean 116.9 FPS, P95 frame time 9.3 ms, 1.1 % frames > 16.7 ms
- Jitter (raw, SD): x 1.69 cm, y 1.23 cm, z 1.09 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_exponential run 7 (2026-11-30 23:31)

- Duration: 30 s (+10 s warm-up), smoothing: Exponential
- Files: smoothing_exponential_run7_tracking.csv, smoothing_exponential_run7_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.9 ms
- Rendering: mean 116.0 FPS, P95 frame time 9.2 ms, 1.6 % frames > 16.7 ms
- Jitter (raw, SD): x 1.15 cm, y 0.69 cm, z 1.10 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_adaptive_exponential run 7 (2026-11-30 23:32)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: smoothing_adaptive_exponential_run7_tracking.csv, smoothing_adaptive_exponential_run7_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.5 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.2 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.72 cm, y 0.37 cm, z 0.90 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_adaptive_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_moving_average run 7 (2026-11-30 23:33)

- Duration: 30 s (+10 s warm-up), smoothing: Moving average
- Files: smoothing_moving_average_run7_tracking.csv, smoothing_moving_average_run7_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.7 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.1 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.95 cm, y 0.46 cm, z 1.05 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_moving_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "moving_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_weighted_average run 7 (2026-11-30 23:34)

- Duration: 30 s (+10 s warm-up), smoothing: Weighted moving average
- Files: smoothing_weighted_average_run7_tracking.csv, smoothing_weighted_average_run7_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.5 ms, P95 14.0 ms
- Rendering: mean 117.2 FPS, P95 frame time 9.2 ms, 1.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.40 cm, y 0.52 cm, z 0.85 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_weighted_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "weighted_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_butterworth run 7 (2026-11-30 23:34)

- Duration: 30 s (+10 s warm-up), smoothing: Butterworth
- Files: smoothing_butterworth_run7_tracking.csv, smoothing_butterworth_run7_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.7 ms
- Rendering: mean 118.5 FPS, P95 frame time 9.1 ms, 0.5 % frames > 16.7 ms
- Jitter (raw, SD): x 1.64 cm, y 0.54 cm, z 1.23 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_butterworth",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "butterworth",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_savitzky_golay run 7 (2026-11-30 23:35)

- Duration: 30 s (+10 s warm-up), smoothing: Causal Savitzky-Golay
- Files: smoothing_savitzky_golay_run7_tracking.csv, smoothing_savitzky_golay_run7_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.8 ms, P95 13.5 ms
- Rendering: mean 118.6 FPS, P95 frame time 9.2 ms, 0.4 % frames > 16.7 ms
- Jitter (raw, SD): x 2.25 cm, y 0.52 cm, z 1.04 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_savitzky_golay",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "savitzky_golay",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 8 (2026-11-30 23:36)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run8_tracking.csv, smoothing_raw_run8_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.6 ms, P95 13.3 ms
- Rendering: mean 9.9 FPS, P95 frame time 102.1 ms, 100.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.86 cm, y 0.51 cm, z 1.34 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_exponential run 8 (2026-11-30 23:36)

- Duration: 30 s (+10 s warm-up), smoothing: Exponential
- Files: smoothing_exponential_run8_tracking.csv, smoothing_exponential_run8_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.6 ms, P95 13.7 ms
- Rendering: mean 119.8 FPS, P95 frame time 9.1 ms, 0.1 % frames > 16.7 ms
- Jitter (raw, SD): x 1.84 cm, y 0.92 cm, z 3.68 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_adaptive_exponential run 8 (2026-11-30 23:37)

- Duration: 30 s (+10 s warm-up), smoothing: Adaptive exponential
- Files: smoothing_adaptive_exponential_run8_tracking.csv, smoothing_adaptive_exponential_run8_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 11.5 ms, P95 15.5 ms
- Rendering: mean 109.4 FPS, P95 frame time 16.7 ms, 5.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.38 cm, y 0.44 cm, z 0.67 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_adaptive_exponential",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "adaptive_exponential",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_moving_average run 8 (2026-11-30 23:38)

- Duration: 30 s (+10 s warm-up), smoothing: Moving average
- Files: smoothing_moving_average_run8_tracking.csv, smoothing_moving_average_run8_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.6 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.1 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.60 cm, y 0.39 cm, z 1.05 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_moving_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "moving_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_weighted_average run 8 (2026-11-30 23:38)

- Duration: 30 s (+10 s warm-up), smoothing: Weighted moving average
- Files: smoothing_weighted_average_run8_tracking.csv, smoothing_weighted_average_run8_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 12.0 ms, P95 15.9 ms
- Rendering: mean 112.6 FPS, P95 frame time 9.8 ms, 2.9 % frames > 16.7 ms
- Jitter (raw, SD): x 0.46 cm, y 0.30 cm, z 0.70 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_weighted_average",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "weighted_average",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_butterworth run 8 (2026-11-30 23:39)

- Duration: 30 s (+10 s warm-up), smoothing: Butterworth
- Files: smoothing_butterworth_run8_tracking.csv, smoothing_butterworth_run8_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.6 ms, P95 13.6 ms
- Rendering: mean 120.0 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 1.03 cm, y 0.38 cm, z 1.01 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_butterworth",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "butterworth",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_savitzky_golay run 8 (2026-11-30 23:40)

- Duration: 30 s (+10 s warm-up), smoothing: Causal Savitzky-Golay
- Files: smoothing_savitzky_golay_run8_tracking.csv, smoothing_savitzky_golay_run8_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.5 ms
- Rendering: mean 119.9 FPS, P95 frame time 9.1 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.96 cm, y 0.70 cm, z 0.63 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_savitzky_golay",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "savitzky_golay",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

## smoothing_raw run 9 (2026-11-30 23:41)

- Duration: 30 s (+10 s warm-up), smoothing: Raw (no smoothing)
- Files: smoothing_raw_run9_tracking.csv, smoothing_raw_run9_render.csv
- Tracking: 889 frames, 0.0 % lost, 29.6 Hz
- Tracking latency: median 10.7 ms, P95 13.5 ms
- Rendering: mean 119.9 FPS, P95 frame time 9.0 ms, 0.0 % frames > 16.7 ms
- Jitter (raw, SD): x 0.81 cm, y 0.62 cm, z 0.67 cm

experiment_config.json:
```json
{
    "experiment": "smoothing_raw",
    "duration_s": 30,
    "warmup_s": 10,
    "close_when_done": true,
    "folder": "../results",
    "notes": ""
}
```
config.json:
```json
{
    "camera_index": 0,
    "screen_width_cm": 34.5,
    "screen_height_cm": 19.4,
    "camera_offset_y_cm": 10.4,
    "frame_width": 640,
    "frame_height": 480,
    "ipd_cm": 6.3,
    "hvid_cm": 1.17,
    "focal_px": 486.3,
    "show_visualization": true,
    "logging_enabled": true,
    "model_path": "face_landmarker.task",
    "model_url": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "smoothing": {
        "initial_method": "raw",
        "cycle_order": [
            "raw",
            "exponential",
            "adaptive_exponential",
            "moving_average",
            "weighted_average",
            "butterworth",
            "savitzky_golay"
        ],
        "cycle_key": "f",
        "popup_seconds": 2.0,
        "exponential": {
            "alpha": 0.5
        },
        "adaptive_exponential": {
            "alpha": 0.5,
            "speed_gain": 0.01
        },
        "moving_average": {
            "window_size": 5
        },
        "weighted_average": {
            "weights": [
                1,
                2,
                3,
                4,
                5
            ]
        },
        "butterworth": {
            "cutoff_hz": 3.0,
            "order": 2,
            "sample_rate_hz": 30.0
        },
        "savitzky_golay": {
            "window_size": 7,
            "polynomial_order": 2
        }
    }
}
```

