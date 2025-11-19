# PRE-DEVELOPMENT STAGE :
print("##############PRE-DEVELOPMENT STAGE#################")
import re
import string
import pandas as pd
from urllib.parse import urlparse
from tld import get_tld
import tldextract
import hashlib
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.layers import Input, Dense, Dropout, Conv1D, MaxPooling1D, Flatten
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from sklearn.utils import shuffle
from tensorflow.keras.layers import average
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression

urls_data = pd.read_csv('Dataset/phishing_site_urls.csv')
print(urls_data.head())
# Count the number of samples in each class
class_counts = urls_data['Label'].value_counts()
print(class_counts)
# Create a DataFrame to store balanced data
    # Return the length of the remaining URL
    return len(url)
balanced_df['url_len'] = balanced_df['URL'].apply(lambda x: get_url_length(str(x)))
print(balanced_df.head())

def extract_pri_domain(url):
    try:
        res = get_tld(url, as_object = True, fail_silently=False,fix_protocol=True)
        pri_domain= res.parsed_url.netloc
    except :
        pri_domain= Nonebalanced_df['letters_count']        = balanced_df['URL'].apply(lambda x: count_letters(x))
balanced_df['digits_count']         = balanced_df['URL'].apply(lambda x: count_digits(x))
balanced_df['special_chars_count']  = balanced_df['URL'].apply(lambda x: count_special_chars(x))
print(balanced_df.head())

def has_shortening_service(url):
    pattern = re.compile(r'https?://(?:www\.)?(?:\w+\.)*(\w+)\.\w+')
    match = pattern.search(url)
    
    if match:
        domain = match.group(1)
        common_shortening_services = ['bit', 'goo', 'tinyurl', 'ow', 't', 'is',
                                      'cli', 'yfrog', 'migre', 'ff', 'url4', 'twit',
                                      'su', 'snipurl', 'short', 'BudURL', 'ping', 
                                      'post', 'Just', 'bkite', 'snipr', 'fic', 
                                      'loopt', 'doiop', 'short', 'kl', 'wp', 
                                      'rubyurl', 'om', 'to', 'bit', 't', 'lnkd',         'scrnch', 'filoops', 'vzturl', 'qr', '1url', 
                                      'tweez', 'v', 'tr', 'link', 'zip']
        
        if domain.lower() in common_shortening_services:
            return 1
    return 0
balanced_df['shortened']  = balanced_df['URL'].apply(lambda x: has_shortening_service(x))
print(balanced_df.head())

def abnormal_url(url):
    parsed_url = urlparse(url)
    netloc = parsed_url.netloc
    if netloc:
        netloc = str(netloc)
        match = re.search(netloc, url)
    return 0
balanced_df['have_ip']  = balanced_df['URL'].apply(lambda x: have_ip_address(x))
balanced_df.head()


balanced_df.isnull().sum()


balanced_df.fillna(0,inplace=True)
balanced_df.isnull().sum()

def get_url_region(primary_domain):
    ccTLD_to_region = { ".ac": "Ascension Island",    ".ad": "Andorra",    ".ae": "United Arab Emirates",    ".af": "Afghanistan",    ".ag": "Antigua and Barbuda",    ".ai": "Anguilla",    ".al": "Albania",    ".am": "Armenia",
    ".an": "Netherlands Antilles", ".ao": "Angola",    ".aq": "Antarctica",    ".ar": "Argentina",    ".as": "American Samoa",    ".at": "Austria",    ".au": "Australia",    ".aw": "Aruba",
    ".ax": "Åland Islands",    ".az": "Azerbaijan",    ".ba": "Bosnia and Herzegovina",
    ".bb": "Barbados",
    ".bd": "Bangladesh",
    ".be": "Belgium",

    ".bm": "Bermuda",
    ".mh": "Marshall Islands",
    ".mk": "North Macedonia",
    ".ml": "Mali",
    ".mm": "Myanmar",
    ".mn": "Mongolia",
    ".mo": "Macao",
    ".mp": "Northern Mariana Islands",
    ".mq": "Martinique",
X = data.drop(['url_type'], axis=1)
y = data['url_type']

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Feature Extraction using Boosted ConvNeXt
input_layer = Input(shape=(X_scaled.shape[1], 1))
conv1 = Conv1D(filters=32, kernel_size=3, activation='relu')(input_layer)
pool1 = MaxPooling1D(pool_size=2)(conv1)

convnext_model = Model(inputs=input_layer, outputs=output_layer)
X_convnext = np.expand_dims(X_scaled, axis=-1)
X_features = convnext_model.predict(X_convnext)

# Feature Selection using Binary Grey Goose Optimization (BGGO) Algorithm
print('************Feature Selection**************')
# Define and perform feature selection using BGGO
class BGGOFeatureSelector:
    def __init__(self, num_features, num_geese, max_iter):
        self.num_features = num_features
        self.num_geese = num_geese
        self.max_iter = max_iter

    def evaluate_fitness(self, features):
        X_train, X_test, y_train, y_test = train_test_split(features, y, test_size=0.2, random_state=42)
        clf = LogisticRegression(max_iter=1000)  
        clf.fit(X_train, y_train)
        y_pred = clf.predict(X_test)
        return accuracy_score(y_test, y_pred)

    def initialize_population(self):
        return np.random.randint(2, size=(self.num_geese, self.num_features))

    def search(self, X, y):
        population = self.initialize_population()
        best_solution = None
        best_fitness = 0
        
        for _ in range(self.max_iter):
            for i type(bool)])
                if mutated_fitness > best_fitness:
                    best_solution = mutated_solution
                    best_fitness = mutated_fitness
            
            for i in range(self.num_geese):
                population[i] = best_solution
        
        return best_solution
def bggo_feature_selection(X, y, num_features):
    selected_indices = np.random.choice(X.shape[1], num_features, replace=False)
    return selected_indices
feature_selector = BGGOFeatureSelector(num_features=X_features.shape[1], num_geese=10, max_iter=100)
selected_feature_indices = bggo_feature_selection(X_features, y, num_features=10) 
X_selected = X_features[:, selected_feature_indices]
print(X_selected)

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X_selected, y, test_size=0.2, random_state=42)
print
    return generator

def build_discriminator(input_shape):
    discriminator_input = Input(shape=input_shape)
    x = Dense(64, activation='relu')(discriminator_input)
    x = Dropout(0.3)(x)
    x = Dense(32, activation='relu')(x)
    discriminator_output = Dense(1, activation='sigmoid')(x)
    discriminator = Model(discriminator_input, discriminator_output)
    discriminator.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='binary_crossentropy', metrics=['accuracy'])
    return discriminator

# Build CWGAN model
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
epochs = 100
batch_size = 32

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

    # Additional layers
    x = Dense(16, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(8, activation='relu')(x)

    output_layer = Dense(1, activation='sigmoid')(x)  # For binary classification with sigmoid activation
    model = Model(inputs=input_layer, outputs=output_layer)
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    return model

# Define and compile your model (Deformable Convolutional ResNet)
def deformable_conv_resnet(input_shape):
    input_layer = Input(shape=input_shape)
    x = Dense(128, activation='relu')(input_layer)
    x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(32, activation='relu')(x)

    # Additional layers
    x = Dense(16, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(8, activation='relu')(x)

    output_layer = Dense(1, activation='sigmoid')(x)  # For binary classification with sigmoid activation
    model = Model(inputs=input_layer, outputs=output_layer)
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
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
# Load the preprocessed dataset
preprocessed_data = urls_data

# Select random URLs from the dataset
random_urls = preprocessed_data.sample(n=4)['URL']

# Preprocess the selected URLs to extract features
random_urls_features = []
for url in random_urls:
    url_length = get_url_length(url)
    pri_domain = extract_pri_domain(url)
    letters_count = count_letters(url)
    digits_count = count_digits(url)
    special_chars_count = count_special_chars(url)
    shortened = has_shortening_service(url)
    abnormal = abnormal_url(url)
    secure = secure_http(url)
    have_ip = have_ip_address(url)
    url_region = get_url_region(pri_domain)
    root_domain = extract_root_domain(pri_domain)
    root_domain_hash = hash_encode(root_domain)
    url_region_hash = hash_encode(url_region)
    features = [url_length, letters_count, digits_count, special_chars_count, shortened, abnormal, secure, have_ip, url_region_hash, root_domain_hash]
    random_urls_features.append(features)

random_urls_scaled = scaler.transform(random_urls_features)
print('************Extract Features from the URL*************')
random_urls_convnext = np.expand_dims(random_urls_scaled, axis=-1)
predictions = combined_model.predict(random_urls_convnext)

# Display the true and predicted labels
for i, url in enumerate(random_urls):
    true_label = preprocessed_data.loc[preprocessed_data['URL'] == url, 'url_type'].values[0]
    predicted_label = 'bad' if predictions[i] > 0.5 else 'good'
    print(f"URL: {url}")
    print(f"Predicted Label: {predicted_label}")
    print("-" * 50)
