from collections import defaultdict
import numpy
instructions = defaultdict(list)

variables = {}

with open("input.txt", "r") as f:
    lines = f.readlines()
    for line in lines:
        arg_line = line.strip()
        if arg_line.find("is at") != -1:
            instr_split = arg_line.split(" is at ")
            instructions[instr_split[0].strip()].append(("=", [int(x) for x in instr_split[1].split(",")]))
            variables[instr_split[0].strip()] = 0
        elif arg_line.find("is between") != -1:
            instr_split = arg_line.split(" is between ")
            further_labels = instr_split[1].split(" and ")
            label = instr_split[0].strip()
            instructions[label].append(("||", further_labels))
            variables[label] = 0
            variables[further_labels[1]] = 0
            variables[further_labels[0]] = 0
        elif arg_line.find("is") != -1:
            instr_split = arg_line.split("is")
            args_split = instr_split[1].split(" from ")
            args_coords = [int(x) for x in args_split[0].split(",")]
            label = instr_split[0].strip()
            variables[label] = 0
            variables[args_split[1]] = 0
            instructions[label].append(("->", args_coords,args_split[1]))

vars_list = list(variables.keys())
for i in range(0, len(vars_list)):
    variables[vars_list[i]] = i

#solve for y
coefficients_matrix = []
solutions_vector_x = []
solutions_vector_y = []
for key in instructions.keys():
    for instruction in instructions[key]:
        matrix_row = [0.0]*len(variables)
        if instruction[0] == "=":
            matrix_row[variables[key]] = 1
            solutions_vector_x.append(instruction[1][0])
            solutions_vector_y.append(instruction[1][1])
        if instruction[0] == "||":
            matrix_row[variables[key]] = -1
            first_arg = instruction[1][0]
            second_arg = instruction[1][1]
            matrix_row[variables[first_arg]] = 0.5
            matrix_row[variables[second_arg]] = 0.5
            solutions_vector_x.append(0)
            solutions_vector_y.append(0)
        if instruction[0] == "->":
            matrix_row[variables[key]] = -1
            solutions_vector_x.append(-1*instruction[1][0])
            solutions_vector_y.append(-1*instruction[1][1])
            matrix_row[variables[instruction[2]]] = 1
        coefficients_matrix.append(matrix_row)

solutions_x = numpy.linalg.lstsq(coefficients_matrix, solutions_vector_x, rcond=1)
solutions_y = numpy.linalg.lstsq(coefficients_matrix, solutions_vector_y, rcond=-1)
print(solutions_x[0][variables['X']], solutions_y[0][variables['X']])
