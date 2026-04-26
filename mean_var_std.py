import numpy as np
def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    matrix = np.array(list).reshape(3,3)
    mean_coloumn = matrix.mean(axis = 0).tolist()
    mean_rows = matrix.mean(axis = 1).tolist() 
    mean_all =  matrix.mean().item()
    variance_coloums = matrix.var(axis = 0).tolist()
    variance_row = matrix.var(axis = 1).tolist()
    variance_all = matrix.var().item()
    std_coloumns = matrix.std(axis = 0).tolist()
    std_rows = matrix.std(axis = 1).tolist()
    std_all = matrix.std().item()
    max_coloumns = matrix.max(axis = 0).tolist()
    max_rows = matrix.max(axis = 1).tolist()
    max_all = matrix.max().item()
    min_coloums =  matrix.min(axis = 0).tolist()
    min_rows =  matrix.min(axis = 1).tolist()
    min_all = matrix.min().item()
    sum_coloumns =  matrix.sum(axis = 0).tolist()
    sum_rows =  matrix.sum(axis = 1).tolist()   
    sum_all =  matrix.sum().item()

    calculations = {
  'mean': [mean_coloumn, mean_rows, mean_all],
  'variance': [variance_coloums, variance_row, variance_all],
  'standard deviation': [std_coloumns, std_rows, std_all],
  'max': [max_coloumns, max_rows, max_all],
  'min': [min_coloums, min_rows, min_all],
  'sum': [sum_coloumns, sum_rows, sum_all]
}
    
    return calculations


