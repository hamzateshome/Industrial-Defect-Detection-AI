import tensorflow as tf
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.models import Model

def build_industrial_model(num_classes=2):
    # 1. Load ResNet50: A powerful model used in industrial vision
    # we exclude the top layer to add our own 'Mechatronics' classifier
    base_model = ResNet50(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    
    # 2. Add custom layers for defect detection (e.g., Crack vs. No-Crack)
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(1024, activation='relu')(x)
    predictions = Dense(num_classes, activation='softmax')(x)
    
    model = Model(inputs=base_model.input, outputs=predictions)
    
    # 3. Freeze base layers to keep existing 'knowledge'
    for layer in base_model.layers:
        layer.trainable = False
        
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model

if __name__ == "__main__":
    print("Initializing Industrial Inspection Model...")
    model = build_industrial_model()
    model.summary() # This prints the 'Architecture'—recruiters love seeing this!
