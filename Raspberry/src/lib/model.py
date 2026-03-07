import numpy as np
import onnxruntime as ort

session = ort.InferenceSession("../PyTorch/results/pirnn.onnx")
session.set_providers(["CPUExecutionProvider"])

input_name = session.get_inputs()[0].name
output_name = session.get_outputs()[0].name


# Data for normalization
in_min = np.array([2.9700, 2.9700, 21.5000])
in_max = np.array([26.7300, 26.7300, 34.0000])
out_min = np.array([2.9700, 2.9700])
out_max = np.array([26.7300, 26.7300])


def normalize(x: np.ndarray) -> np.ndarray:
    return ((x - in_min) / (in_max - in_min)) * 2.0 - 1.0


def denormalize(y: np.ndarray) -> np.ndarray:
    return ((y + 1.0) / 2.0) * (out_max - out_min) + out_min


def neural_network(x: np.ndarray) -> np.ndarray:
    """
    Run the neural network model (ONNX).

    :param x: shape (STEPS, INPUT_SIZE)
    :return y: shape (OUTPUT_SIZE,)
    """
    x = normalize(x)
    x = x.astype(np.float32)
    x = np.expand_dims(x, axis=0)

    y = np.array(session.run(None, {input_name: x}))
    y = denormalize(y[0][0])
    return y
