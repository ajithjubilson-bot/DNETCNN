# PRE-DEVELOPMENT STAGE :
print("##############PRE-DEVELOPMENT STAGE#################")
import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.layers import Input, Dense, Dropout, Conv1D, MaxPooling1D
# Feature Extraction using ConvNext
input_layer = Input(shape=(X_scaled.shape[1], 1))
conv1 = Conv1D(filters=32, kernel_size=3, activation='relu')(input_layer)
pool1 = MaxPooling1D(pool_size=2)(conv1)
conv2 = Conv1D(filters=64, kernel_size=3, activation='relu')(pool1)
pool2 = MaxPooling1D(pool_size=2)(conv2)
flatten = Flatten()(pool2)
output_layer = Dense(64, activation='relu')(flatten)
convnext_model = Model(inputs=input_layer, outputs=output_layer)
X_convnext = np.expand_dims(X_scaled, axis=-1)
X_features = convnext_model.predict(X_convnext)

# Feature Selection using Binary Grey Goose Optimization (BGGO) Algorithm
print('************Feature Selection**************')
# Define and perform feature selection using BGGO
class BGGOFeatureSelector:
    def __init__(self, num_features, num_geese, max_iter):
        self.num_features = num_features
        return np.random.randint(2, size=(self.num_geese, self.num_features))

    def search(self, X, y):
        population = self.initialize_population()
        best_solution = None
        best_fitness = 0
        
        for _ in range(self.max_iter):
            for i in range(self.num_geese):
                mutated_solution = population[i].copy()
            
            for i in range(self.num_geese):
                population[i] = best_solution
        
        return best_solution
def bggo_feature_selection(X, y, num_features):
    selected_indices = np.random.choice(X.shape[1], num_features, replace=False)
    return selected_indices
feature_selector = BGGOFeatureSelector(num_features=X_features.shape[1], num_geese=10, max_iter=100)
# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X_selected, y, test_size=0.2, random_state=42)
    x = generator(cwgan_input)
    cwgan_output = discriminator(x)
    cwgan = Model(cwgan_input, cwgan_output)
    cwgan.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='binary_crossentropy
print('************Data Balancing**************')
# Define Generator and Discriminator for CWGAN
def build_generator(latent_dim):
    generator_input = Input(shape=(latent_dim,))
    x = Dense(128, activation='relu')(generator_input)
    return generator

def build_discriminator(input_shape):
    discriminator_input = Input(shape=input_shape)
    x = Dense(64, activation='relu')(discriminator_input)
    x = Dropout(0.3)(x)
    x = Dense(32, activation='relu')(x)
    x = generator(cwgan_input)
    cwgan_output = discriminator(x)
    cwgan = Model(cwgan_input, cwgan_output)
    cwgan.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='binary_crossentropy
# Build CGAN model
def build_cwgan(generator, discriminator):
    discriminator.trainable = False
    cwgan_input = Input(shape=(100,))  # Latent dimension size
    x = generator(cwgan_input)
    cwgan_output = discriminator(x)
    cwgan = Model(cwgan_input, cwgan_output)
    cwgan.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='binary_crossentropy')
    return cwgan

# Create instances of generator and discriminator
generator = build_generator(100)  # Latent dimension size
discriminator = build_discriminator(X_train.shape[1])

# Build CWGAN
cwgan = build_cwgan(generator, discriminator)

# Training CWGAN
epochs = 100    x = generator(cwgan_input)
    cwgan_output = discriminator(x)
    cwgan = Model(cwgan_input, cwgan_output)
    cwgan.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='binary_crossentropy
batch_si    x = generator(cwgan_input)
    cwgan_output = discriminator(x)
    cwgan = Model(cwgan_input, cwgan_output)
    cwgan.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='binary_crossentropyze = 32

for epoch in range(epochs):
    noise = np.random.normal(0, 1, (X_train.shape[0], 100))  # Latent dimension size
    generated_data = generator.predict(noise)
    cwgan_loss = cwgan.train_on_batch(noise, np.zeros((X_train.shape[0], 1)))

    # Print progress
    print(f"Epoch {epoch+1}, CWGAN Loss: {cwgan_loss}")

# Now use the generated data for training
X_train_balanced = np.concatenate((X_train, generated_data))
y_train_balanced = np.concatenate((y_train, np.ones(X_train.shape[0])))

# Shuffle balanced data
X_train_balanced, y_train_balanced = shuffle(X_train_balanced, y_train_balanced)
print('************Classification**************')
# Define and compile your model (Pyramid-based Depthwise Separable MobileNetV3)
def pyramid_mobile_net_v3(input_shape):
    input_layer = Input(shape=input_shape)
    x = Dense(128, activation='relu')(input_layer)
    x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(32, activation='relu')(x)
    output_layer = Dense(1, activation='sigmoid')(x)  # For binary classification
    model = Model(inputs=input_layer, outputs=output_layer)
    return model
def deformable_conv_resnet(input_shape):
    input_layer = Input(shape=input_shape)
    x = Dense(128, activation='relu')(input_layer)
    x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(32, activation='relu')(x)
    output_layer = Dense(1, activation='sigmoid')(x)  # For binary classification
    model = Model(inputs=input_layer, outputs=output_layer)
    return model


# Define the combined model
def combined_model(input_shape):
    input_layer = Input(shape=input_shape)
    
    # Instantiate both models
    pyramid_mobile_net_v3_output = pyramid_mobile_net_v3(input_shape)(input_layer)
    deformable_conv_resnet_output = deformable_conv_resnet(input_shape)(input_layer)

    # Concatenate or average the outputs
    # combined_output = concatenate([pyramid_mobile_net_v3_output, deformable_conv_resnet_output])
    combined_output = average([pyramid_mobile_net_v3_output, deformable_conv_resnet_output])
    
    # Final classification layer
    output_layer = Dense(1, activation='sigmoid')(combined_output)  # For binary classification
    
    # Create the model
    model = Model(inputs=input_layer, outputs=output_layer)
    
    return model

# Define and compile the combined model
combined_model = combined_model(X_train_balanced.shape[1])
combined_model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Train the combined model with balanced data
combined_model.fit(X_train_balanced, y_train_balanced, epochs=200, batch_size=32, validation_data=(X_test, y_test))

# DEVELOPMENT STAGE :
print("##############DEVELOPMENT STAGE#################")
# Select 5 data points from the dataset
sample_data = X_scaled[:5]

# Preprocess the sample data
print('************Extract Features from the URL*************')
sample_data_convnext = np.expand_dims(sample_data, axis=-1)
sample_data_features = convnext_model.predict(sample_data_convnext)
sample_data_selected = sample_data_features[:, selected_feature_indices]

# Make predictions using the trained combined model
predictions = combined_model.predict(sample_data_selected)

# Define a threshold
threshold = 0.5

# Convert predictions to binary labels
binary_predictions = [1 if prediction > threshold else 0 for prediction in predictions]

# Print the binary predictions
print("Predictions:")
for i, prediction in enumerate(binary_predictions):
    print(f"{i+1}: {'Phishing' if prediction == 1 else 'Not Phishing'}")
    print("-" * 50)