import anvil.server
import numpy as np
import tensorflow as tf
from tensorflow import keras

# Load the model
cnn_model = tf.keras.models.load_model("c4_cnn_model.h5")  # Use .keras format

transformer_model = tf.keras.models.load_model("c4_transformer.h5")

#transformer_model = tf.keras.models.load_model("c4_transformer.keras")  # Use .keras format


# Connect to Anvil using your uplink key
#Albert's
anvil.server.connect("server_GSMGOFIOHYQOZ6GGKIUC7H36-PZI42UNKT3SRZH2W")
# Mine
#anvil.server.connect("server_EQDNEF4NYDK5V6KTONNRV5YK-3EM4PJCO3IYPQJ67")

@anvil.server.callable
def predict_best_move_cnn(board_state):
    board_array = np.array(board_state).reshape(1, 6, 7, 2)
    prediction = cnn_model.predict(board_array)
    best_move = int(np.argmax(prediction))
    print("RETURNING BEST MOVE FROM CNN")
    return {"best_move": best_move}

@anvil.server.callable
def predict_best_move_transformer(board_state):
    board_array = np.array(board_state).reshape(1, 6, 7, 2)
    prediction = transformer_model.predict(board_array)
    best_move = int(np.argmax(prediction))
    print("RETURNING BEST MOVE FROM TRANSFORMER")
    return {"best_move": best_move}


print("Backend connected to Anvil. Waiting for requests...")

anvil.server.wait_forever()
