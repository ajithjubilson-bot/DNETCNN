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
urls_data = pd.read_csv('Dataset/Phishstorm.csv', sep=',', quotechar='"', encoding='latin1', error_bad_lines=False)
print(urls_data.head())
url_data1=urls_data
# Count the number of samples in each class
class_counts = urls_data['label'].value_counts()
print(class_counts)
# Create a DataFrame to store balanced data
balanced_df = urls_data

print(balanced_df["label"].value_counts())


def get_url_length(url):
    # Remove common prefixes
    prefixes = ['http://', 'https://']
    for prefix in prefixes:
        if url.startswith(prefix):
            url = url[len(prefix):]

    # Remove 'www.' if present
    url = url.replace('www.', '')

    # Return the length of the remaining URL
    return len(url)
balanced_df['url_len'] = balanced_df['domain'].apply(lambda x: get_url_length(str(x)))
print(balanced_df.head())

def extract_pri_domain(url):
    try:
        res = get_tld(url, as_object = True, fail_silently=False,fix_protocol=True)
        pri_domain= res.parsed_url.netloc
    except :
        pri_domain= None
    return pri_domain
balanced_df['pri_domain'] = balanced_df['domain'].apply(lambda x: extract_pri_domain(x))
print(balanced_df.head())

def count_letters(url):
    num_letters = sum(char.isalpha() for char in url)
    return num_letters

def count_digits(url):
    num_digits = sum(char.isdigit() for char in url)
    return num_digits

def count_special_chars(url):
    special_chars = set(string.punctuation)
    num_special_chars = sum(char in special_chars for char in url)
    return num_special_chars
balanced_df['letters_count']        = balanced_df['domain'].apply(lambda x: count_letters(x))
balanced_df['digits_count']         = balanced_df['domain'].apply(lambda x: count_digits(x))
balanced_df['special_chars_count']  = balanced_df['domain'].apply(lambda x: count_special_chars(x))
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
                                      'rubyurl', 'om', 'to', 'bit', 't', 'lnkd', 
                                      'db', 'qr', 'adf', 'goo', 'bitly', 'cur', 
                                      'tinyurl', 'ow', 'bit', 'ity', 'q', 'is', 
                                      'po', 'bc', 'twitthis', 'u', 'j', 'buzurl', 
                                      'cutt', 'u', 'yourls', 'x', 'prettylinkpro', 
                                      'scrnch', 'filoops', 'vzturl', 'qr', '1url', 
                                      'tweez', 'v', 'tr', 'link', 'zip']
        
        if domain.lower() in common_shortening_services:
            return 1
    return 0
balanced_df['shortened']  = balanced_df['domain'].apply(lambda x: has_shortening_service(x))
print(balanced_df.head())

def abnormal_url(url):
    parsed_url = urlparse(url)
    netloc = parsed_url.netloc
    if netloc:
        netloc = str(netloc)
        match = re.search(netloc, url)
        if match:
            return 1
    return 0
balanced_df['abnormal_url']  = balanced_df['domain'].apply(lambda x: abnormal_url(x))
print(balanced_df.head())

def secure_http(url):
    return int(urlparse(url).scheme == 'https')
balanced_df['secure_http']  = balanced_df['domain'].apply(lambda x: secure_http(x))
balanced_df.head()


import ipaddress
def have_ip_address(url):
    try:
        parsed_url = urlparse(url)
        if parsed_url.hostname:
            ip = ipaddress.ip_address(parsed_url.hostname)
            return isinstance(ip, (ipaddress.IPv4Address, ipaddress.IPv6Address))
    except ValueError:
        pass  # Invalid hostname or IP address

    return 0
balanced_df['have_ip']  = balanced_df['domain'].apply(lambda x: have_ip_address(x))
balanced_df.head()


balanced_df.isnull().sum()


balanced_df.fillna(0,inplace=True)
balanced_df.isnull().sum()

def get_url_region(primary_domain):
    ccTLD_to_region = {
    ".ac": "Ascension Island",
    ".ad": "Andorra",
    ".ae": "United Arab Emirates",
    ".af": "Afghanistan",
    ".ag": "Antigua and Barbuda",
    ".ai": "Anguilla",
    ".al": "Albania",
    ".am": "Armenia",
    ".an": "Netherlands Antilles",
    ".ao": "Angola",
    ".aq": "Antarctica",da",
    ".bn": "Brunei Darussalam",
    ".bo": "Bolivia",
    ".br": "Brazil",
    ".bs": "Bahamas",
    ".bt": "Bhutan",
    ".bv": "Bouvet Island",
    ".bw": "Botswana",
    ".by": "Belarus",
    ".bz": "Belize",
    ".ca": "Canada",
    ".cc": "Cocos Islands",
    ".cd": "Democratic Republic of the Congo",
    ".cf": "Central African Republic",
    ".cg": "Republic of the Congo",
    ".ch": "Switzerland",
    ".ci": "Côte d'Ivoire",
    ".ck": "Cook Islands",
    ".cl": "Chile",
    ".cm": "Cameroon",
    ".cn": "China",
    ".co": "Colombia",
    ".cr": "Costa Rica",
    ".cu": "Cuba",
    ".cv": "Cape Verde",
    ".lt": "Lithuania",
    ".lu": "Luxembourg",
    ".lv": "Latvia",
    ".ly": "Libya",
    ".ma": "Morocco",
    ".mc": "Monaco",
    ".md": "Moldova",
    ".me": "Montenegro",
    ".mf": "Saint Martin (French part)",
    ".mg": "Madagascar",
    ".mh": "Marshall Islands",
    ".mk": "North Macedonia",
    ".ml": "Mali",
    ".mm": "Myanmar",
    ".mn": "Mongolia",
    ".mo": "Macao",
  
    ".no": "Norway",
    ".np": "Nepal",
    ".nr": "Nauru",
    ".nu": "Niue",
    ".nz": "New Zealand",
    ".om": "Oman",
    ".pa": "Panama",
    ".pe": "Peru",
    ".pf": "French Polynesia",
    ".pg": "Papua New Guinea",
    ".ph": "Philippines",
    ".pk": "Pakistan",
    ".pl": "Poland",
    ".pm": "Saint Pierre and Miquelon",
    ".pn": "Pitcairn",

    ".sc": "Seychelles",
    ".sd": "Sudan",
    ".se": "Sweden",
    ".sg": "Singapore",
    ".sh": "Saint Helena",
    ".si": "Slovenia",
    ".sj": "Svalbard and Jan Mayen",
    ".sk": "Slovakia",
    ".sl": "Sierra Leone",
    ".sm": "San Marino",
    ".sn": "Senegal",
    ".so": "Somalia",
    ".sr": "Suriname",
    ".ss": "South Sudan",
    ".st": "São Tomé and Príncipe",
    ".sv": "El Salvador",
    ".sx": "Sint Maarten (Dutch part)",
    ".sy": "Syria",
    ".sz": "Eswatini",

len(data['root_domain'].value_counts())


def hash_encode(category):
    hash_object = hashlib.md5(category.encode())
    return int(hash_object.hexdigest(), 16) % (10 ** 8)
data['root_domain'] = data['root_domain'].apply(hash_encode)
data['url_region'] = data['url_region'].apply(hash_encode)
data.head()


data.shape

data.isnull().sum()

print(data.columns)
# Save the processed DataFrame to a CSV file
#data.to_csv('output/urlset_processed.csv', index=False)

print(data.info())
# Separate features and labels
X = data.drop(['label'], axis=1)
y = data['label']

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Feature Extraction using ConvNext
input_layer = Input(shape=(X_scaled.shape[1], 1))
conv1 = Conv1D(filters=32, kernel_size=3, activation='relu')(input_layer)
pool1 = MaxPooling1D(pool_size=2)(conv1)
conv2 = Conv1D(filters=64, kernel_size=3, activation='reprint('************Feature Selection**************')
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
 range(self.num_geese):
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

print('************Data Balancing**************')
# Define Generator and Discriminator for CWGAN
def build_generator(latent_dim):
    generator_input = Input(shape=(latent_dim,))
    x = Dense(128, activation='relu')(generator_input)
    x = Dense(64, activation='relu')(x)
    generator_output = Dense(X_train.shape[1], activation='tanh')(x)  # Generate features, input shape
    generator = Model(generator_input, generator_output)
    return generator

def build_discriminator(input_shape):
    discriminator_input = Input(shape=input_shape)
    x = Dense(64, activation='relu')(discriminator_input)
    x = Dropout(0.3)(x)ator.trainable = False
    cgan_input = Input(shape=(100,))  # Latent dimension size
    x = generator(cgan_input)
    cgan_output = discriminator(x)
    cgan = Model(cgan_input, cgan_output)
    cgan.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='binary_crossentropy')
    return cgan

# Create instances of generator and discriminator
generator = build_generator(100)  # Latent dimension size
discriminator = build_discriminator(X_train.shape[1])

# Build CWGAN
cgan = build_cgan(generator, discriminator)

# Training CWGAN
epochs = 100
batch_size = 32

for epoch in range(epochs):
    noise = np.random.normal(0, 1, (X_train.shape[0], 100))  # Latent dimension size
    generated_data = generator.predict(noise)
    cgan_loss = cgan.train_on_batch(noise, np.zeros((X_train.shape[0], 1)))

    # Print progress
    print(f"Epoch {epoch+1}, CWGAN Loss: {cgan_loss}")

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
    output_layer =    x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(32, activation='relu')(x)
    output_layer = Dense(1, activation='sigmoid')(x)  # For binary classification
    model = Model(inputs=input_layer, outputs=output_layer)
    return model
def deformable_conv_resnet(input_shape): Dense(1, activation='sigmoid')(combined_output)  # For binary classification
    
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

# Load the dataset
preprocessed_data = pd.read_csv('Dataset/Phishstorm.csv', sep=',', quotechar='"', encoding='latin1', error_bad_lines=False)

# Select random data points from the dataset
random_data = prep    x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(32, activation='relu')(x)
    output_layer = Dense(1, activation='sigmoid')(x)  # For binary classification
    model = Model(inputs=input_layer, outputs=output_layer)
    return model
def deformable_conv_resnet(input_shape):rocessed_data.sample(n=5)  # Select 5 random data points

# Preprocess the selected URLs and other data to extract features
random_data_features = []
for _, row in random_data.iterrows():
    url = row['domain']
    other_data = row.drop(['domain','ranking', 'mld_res', 'jaccard_ARrd', 'jaccard_ARrem','label'])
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
        x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(32, activation='relu')(x)
    output_layer = Dense(1, activation='sigmoid')(x)  # For binary classification
    model = Model(inputs=input_layer, outputs=output_layer)
    return model
def deformable_conv_resnet(input_shape):
    url_features = [url_length, letters_count, digits_count, special_chars_count, shortened, abnormal, secure, have_ip, url_region_hash, root_domain_hash]
    other_data_features = other_data.tolist()
    
    combined_features = url_features + other_data_features
    random_data_features.append(combined_features)


# Standardize the features using the previously fitted scaler
data_scaled = scaler.transform(random_data_features)

# Feature extraction using ConvNext model
print('************Extract Features from the URL*************')
data_convnext = np.expand_dims(data_scaled, axis=-1)
data_features = convnext_model.predict(data_convnext)
selected_feature_indices = bggo_feature_selection(data_features, y, num_features=10)
data_selected = data_features[:, selected_feature_indices]
# Step 5: Make predictions using the trained combined model
predictions = combined_model.predict(data_selected)
    x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(32, activation='relu')(x)
    output_layer = Dense(1, activation='sigmoid')(x)  # For binary classification
    model = Model(inputs=input_layer, outputs=output_layer)
    return model
def deformable_conv_resnet(input_shape):
# Display the true and predicted labels
for i, (_, row) in enumerate(random_data.iterrows()):
    true_label = row['label']
    predicted_label = 'phishing' if predictions[i] > 0.5 else 'legitimate'
    true_label_text = 'phishing' if true_label == 1 else 'legitimate'
    print(f"URL : {row['domain']}")
    print(f"Predicted Label: {predicted_label}")
    print("-" * 50)

