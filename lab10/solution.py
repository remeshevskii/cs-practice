import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    return np.arange(rows * columns).reshape(rows, columns).tolist()

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[list[float]]:
    arr = np.asarray(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    arr = np.asarray(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    arr_m = np.asarray(matrix)
    arr_v = np.asarray(vector)
    return (arr_m @ arr_v).tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    arr_l = np.asarray(left)
    arr_r = np.asarray(right)
    return (arr_l @ arr_r).tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.asarray(matrix)
    return arr.T.tolist()

def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    arr_m = np.asarray(matrix)
    arr_v = np.asarray(vector)
    result = np.linalg.solve(arr_m, arr_v)
    return np.round(result, 6).tolist()

def tensor_channel_mean(tensor: list) -> list:
    arr = np.asarray(tensor)
    return np.round(arr.mean(axis=-1), 6).tolist()

def point_distance(first: list[float], second: list[float]) -> float:
    arr_first = np.asarray(first)
    arr_second = np.asarray(second)
    dist = np.linalg.norm(arr_first - arr_second)
    return round(float(dist), 6)