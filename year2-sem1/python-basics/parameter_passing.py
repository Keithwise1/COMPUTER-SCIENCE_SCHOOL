class Ref:
    def __init__(self, value):
        self.value = value

def modify_by_value(x):
    print(f"Inside function, before modification: {x}")
    x = 10
    print(f"Inside function, after modification: {x}")

def modify_by_variable(my_list):
    print(f"Inside function, before modification: {my_list}")
    my_list[0] = 10
    print(f"Inside function, after modification: {my_list}")

def modify_by_reference(ref):
    print(f"Inside function, before modification: {ref.value}")
    ref.value = 10
    print(f"Inside function, after modification: {ref.value}")

def demonstrate_parameter_passing(val, var, ref):
    print("---- Inside Function ----")
    print(f"Initial val: {val}")
    print(f"Initial var: {var}")
    print(f"Initial ref: {ref.value}")

    val = 10
    var[0] = 20
    ref.value = 30

    print(f"Modified val: {val}")
    print(f"Modified var: {var}")
    print(f"Modified ref: {ref.value}")
    print("-------------------------")

val_param = 5
var_param = [1, 2, 3]
ref_param = Ref(7)

print("---- Before Function Call ----")
print(f"val_param: {val_param}")
print(f"var_param: {var_param}")
print(f"ref_param: {ref_param.value}")

demonstrate_parameter_passing(val_param, var_param, ref_param)

print("---- After Function Call ----")
print(f"val_param: {val_param}")
print(f"var_param: {var_param}")
print(f"ref_param: {ref_param.value}")
