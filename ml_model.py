from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


def build_ml_dataset(x_data, x_dot_data, u_data):
    """
    Build dataset:
    [x_k, x_dot_k, u_k] -> x_(k+1)
    """
    features = []
    targets = []

    for k in range(len(x_data) - 1):
        features.append([x_data[k], x_dot_data[k], u_data[k]])
        targets.append(x_data[k + 1])

    return features, targets


def split_data(features, targets, train_ratio: float = 0.8):
    """
    Split data into training and testing sets.
    """
    split_index = int(train_ratio * len(features))

    X_train = features[:split_index]
    y_train = targets[:split_index]
    X_test = features[split_index:]
    y_test = targets[split_index:]

    return X_train, y_train, X_test, y_test


def train_next_step_model(features, targets):
    """
    Train a regression model:
    [x_k, x_dot_k, u_k] -> x_(k+1)
    """
    model = LinearRegression()
    model.fit(features, targets)
    return model


def evaluate_model(model, features, targets):
    """
    Evaluate the trained model and return predictions and metrics.
    """
    predictions = model.predict(features)
    mse = mean_squared_error(targets, predictions)
    r2 = r2_score(targets, predictions)
    return predictions, mse, r2