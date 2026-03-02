Industrial Defect Detection System (Quality 4.0) 🏭
This project demonstrates an automated visual inspection system designed to replace manual quality checks on a production line.

🔬 The Engineering Problem
Manual inspection is slow and prone to human error. This system uses ResNet50 (Transfer Learning) to detect micro-cracks and surface anomalies in metal components with high precision.

🚀 Key Technical Features:
Architecture: Deep Residual Network (ResNet50).

Optimization: Layer freezing to ensure high accuracy with small industrial datasets.

Deployment: Designed for Edge Computing (e.g., running on an industrial PC or Jetson Nano) to provide real-time 'Pass/Fail' signals to a PLC.

🔧 Mechatronics Workflow:
Image Acquisition: Triggered by an IR sensor on the conveyor.

AI Inference: Classification of the part.

Actuation: If 'Fail' is detected, a pneumatic arm ejects the part from the line.
