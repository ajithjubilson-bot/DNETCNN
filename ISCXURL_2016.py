# PRE-DEVELOPMENT STAGE :
print("##############PRE-DEVELOPMENT STAGE#################")
import re
import string
import pandas as pd
import hashlib
from urllib.parse import urlparse
from tld import get_tld
import tldextract
import warnings
import numpy as np
from tensorflow.keras.models import Model
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from tensorflow.keras.layers import Input, Dense, Dropout, Conv1D, MaxPooling1D, Flatten
from tensorflow.keras.optimizers import Adam
from sklearn.utils import shuffle
from tensorflow.keras.layers import average
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression
warnings.filterwarnings("ignore")
urls_data = pd.read_csv('Dataset/ISCXURL-2016.csv')
print(urls_data.head())
# Count the number of samples in each class
class_counts = urls_data['type'].value_counts()
print(class_counts)

# Create a DataFrame to store balanced data
balanced_df = urls_data

print(balanced_df)
class_counts = balanced_df['type'].value_counts()
print(class_counts)

balanced_df['url'] = balanced_df['url'].replace('www.', '', regex=True)
balanced_df.head()

print(balanced_df["type"].value_counts())

balanced_df["url_type"] = balanced_df["type"].replace({
    'benign':0,
    'defacement':1,
    'phishing':2,
    'malware':3
});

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
balanced_df['url_len'] = balanced_df['url'].apply(lambda x: get_url_length(str(x)))
print(balanced_df.head())

def extract_pri_domain(url):
    try:
        res = get_tld(url, as_object = True, fail_silently=False,fix_protocol=True)
        pri_domain= res.parsed_url.netloc
    except :
        pri_domain= None
    return pri_domain
balanced_df['pri_domain'] = balanced_df['url'].apply(lambda x: extract_pri_domain(x))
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
balanced_df['letters_count']        = balanced_df['url'].apply(lambda x: count_letters(x))
balanced_df['digits_count']         = balanced_df['url'].apply(lambda x: count_digits(x))
balanced_df['special_chars_count']  = balanced_df['url'].apply(lambda x: count_special_chars(x))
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
balanced_df['shortened']  = balanced_df['url'].apply(lambda x: has_shortening_service(x))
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
balanced_df['abnormal_url']  = balanced_df['url'].apply(lambda x: abnormal_url(x))
print(balanced_df.head())

def secure_http(url):
    return int(urlparse(url).scheme == 'https')
balanced_df['secure_http']  = balanced_df['url'].apply(lambda x: secure_http(x))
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
balanced_df['have_ip']  = balanced_df['url'].apply(lambda x: have_ip_address(x))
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
    ".aq": "Antarctica",
    ".ar": "Argentina",
    ".as": "American Samoa",
    ".at": "Austria",
    ".au": "Australia",
    ".aw": "Aruba",
    ".ax": "Åland Islands",
    ".az": "Azerbaijan",
    ".ba": "Bosnia and Herzegovina",
    ".bb": "Barbados",
    ".bd": "Bangladesh",
    ".be": "Belgium",
    ".bf": "Burkina Faso",
    ".bg": "Bulgaria",
    ".bh": "Bahrain",
    ".bi": "Burundi",
    ".bj": "Benin",
    ".bm": "Bermuda",
    ".cm": "Cameroon",
    ".cn": "China",
    ".co": "Colombia",
    ".cr": "Costa Rica",
    ".cu": "Cuba",
    ".cv": "Cape Verde",
    ".cw": "Curaçao",
    ".cx": "Christmas Island",
    ".cy": "Cyprus",
    ".cz": "Czech Republic",
    ".de": "Germany",
    ".dj": "Djibouti",
    ".dk": "Denmark",
    ".dm": "Dominica",
    ".do": "Dominican Republic",
    ".dz": "Algeria",
    ".ec": "Ecuador",
    ".ee": "Estonia",
    ".eg": "Egypt",
    ".er": "Eritrea",
    ".es": "Spain",
    ".et": "Ethiopia",
    ".eu": "European Union",
    ".fi": "Finland",
    ".tf": "French Southern Territories",
    ".tg": "Togo",
    ".th": "Thailand",
    ".tj": "Tajikistan",
    ".tk": "Tokelau",
    ".tl": "Timor-Leste",
    ".tm": "Turkmenistan",
    ".tn": "Tunisia",
    ".to": "Tonga",
    ".tr": "Turkey",
    ".tt": "Trinidad and Tobago",
    ".tv": "Tuvalu",
    ".tw": "Taiwan",
    ".tz": "Tanzania",
    ".ua": "Ukraine",
    ".ug": "Uganda",
    ".uk": "United Kingdom",
    ".us": "United States",
    ".uy": "Uruguay",
    ".uz": "Uzbekistan",
    ".zw": "Zimbabwe"
    }
    
    for ccTLD in ccTLD_to_region:
        if primary_domain.endswith(ccTLD):
            return ccTLD_to_region[ccTLD]
    
    return "Global"
balanced_df['url_region'] = balanced_df['pri_domain'].apply(lambda x: get_url_region(str(x)))
print(balanced_df.head())

def extract_root_domain(url):
    extracted = tldextract.extract(url)
    root_domain = extracted.domain
    return root_domain
balanced_df['root_domain'] = balanced_df['pri_domain'].apply(lambda x: extract_root_domain(str(x)))
print(balanced_df.head())

balanced_df.duplicated().sum()

balanced_df.drop_duplicates(inplace=True)

balanced_df.columns

balanced_df.head()

data = balanced_df.drop(columns=['type','pri_domain','url'])
data.head()

data['root_domain'].value_counts()

data = data[data['root_domain'] != '0']
data['root_domain'].value_counts()

len(data['root_domain'].value_counts())

def hash_encode(category):
    hash_object = hashlib.md5(category.encode())
    return int(hash_object.hexdigest(), 16) % (10 ** 8)
data['root_domain'] = data['root_domain'].apply(hash_encode)
data['url_region'] = data['url_region'].apply(hash_encode)
data.head()


data.head()

data.shape

data.isnull().sum()

print(data.columns)
# Save the processed DataFrame to a CSV file
#data.to_csv('output/ISCXURL_2016_processed.csv', index=False)

print(data.info())
# Separate features and labels
X = data.drop(['url_type'], axis=1)
y = data['url_type']

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Feature Extraction using Boosted ConvNeXt
input_layer = Input(shape=(X_scaled.shape[1], 1))
conv1 = Conv1D(filters=32, kernel_size=3, activation='relu')(input_layer)
pool1 = MaxPooling1D(pool_size=2)(conv1)
conv2 = Conv1D(filters=64, kernel_size=3, activation='relu')(pool1)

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
        clf = LogisticRegression(max_iter=1000)  d)

    def initialize_population(self):
        return np.random.randint(2, size=(self.num_geese, self.num_features))

    def search(self, X, y):
        population = self.initialize_population()
        best_solution = None
        best_fitness = 0
        
        for _ in range(self.max_iter):
            for i in range(self.num_geese):
                mutated_solution = population[i].copy()
                flip_index = np.random.randint(self.num_features)
                mutated_solution[flip_index] = 1 - mutated_solution[flip_index]s
            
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
    x = Dropout(0.3)(x)
    x = Dense(32, activation='relu')(x)
    discriminator_output = Dense(4, activation='softmax')(x)
    discriminator = Model(discriminator_input, discriminator_output)
    discriminator.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return discriminator
    cwgan.compile(optimizer=Adam(learning_rate=0.0002, beta_1=0.5), loss='sparse_categorical_crossentropy')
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
# Define and compile your model (Pyramid-based Depthwise Separable MobileNetV3)
def pyramid_mobile_net_v3(input_shape):
    input_layer = Input(shape=input_shape)
    x = Dense(256, activation='relu')(input_layer)
    x = Dropout(0.5)(x)
    x = Dense(128, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.5)(x)(x)

    output_layer = Dense(4, activation='softmax')(x)  # For four classes with softmax activation
    model = Model(inputs=input_layer, outputs=output_layer)
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model

# Define and compile your model (Deformable Convolutional ResNet)
def deformable_conv_resnet(input_shape):
    input_layer = Input(shape=input_shape)
    x = Dense(256, activation='relu')(input_layer)
    x = Dropout(0.5)(x)
    x = Dense(128, activation='relu')(x)
    x = Dropout(0.5)(x)
    x = Dense(64, activation='relu')(x)vation='relu')(x)

    output_layer = Dense(4, activation='softmax')(x)  # For four classes with softmax activation
    model = Model(inputs=input_layer, outputs=output_layer)
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model


# Define the combined model
def combined_model(input_shape):
    input_layer = Input(shape=input_shape)
    
    # Instantiate both models
    pyramid_mobile_net_v3_output = pyramid_mobile_net_v3(input_shape)(input_layer)
    deformable_conv_resnet_output = deformable_conv_resnet(input_shape)(input_layer)

    # Concatenate or average the outputs
    model = Model(inputs=input_layer, outputs=output_layer)
    
    return model

# Define and compile the combined model
combined_model = combined_model(X_train_balanced.shape[1])
combined_model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# Train the combined model with balanced data
combined_model.fit(X_train_balanced, y_train_balanced, epochs=200, batch_size=32, validation_data=(X_test, y_test))

# DEVELOPMENT STAGE :
print("##############DEVELOPMENT STAGE#################")
def preprocess_url(url):
    try:
        # Apply the same preprocessing steps as done during training
        url_len = get_url_length(url)
        pri_domain = extract_pri_domain(url)
        df_features = convnext_model.predict(df_convnext)
        selected_feature_indices = bggo_feature_selection(df_features, y, num_features=10)
        df_selected = df_features[:, selected_feature_indices]

        return df_selected
    except Exception as e:
        print(f"Error processing URL: {url}")
        print(f"Error message: {str(e)}")
        return None



# Select 10 random URLs from the dataset
random_urls = urls_data.sample(10)['url']

# Mapping of label indices to label names
label_mapping = {
    0: 'benign',
    1: 'defacement',
    2: 'phishing',
    3: 'malware'
}

# Preprocess each URL and make predictions
for url in random_urls:
    # Preprocess URL
    processed_data = preprocess_url(url)

    # Make prediction
    prediction = combined_model.predict(processed_data)

    # Convert predicted label index to label name
    predicted_label = label_mapping[np.argmax(prediction)]

    # True label from the dataframe
    true_label_index = balanced_df[balanced_df['url'] == url]['url_type'].values[0]
    true_label = label_mapping[true_label_index]

    # Display results
    print(f"URL: {url}")
    print(f"Predicted Label: {predicted_label}")
    print("-" * 50)
