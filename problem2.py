import numpy as np

#Coordinate system
class CoordinateSystem:
    def __init__(self, origin : list, matrix : list):
        if len(origin) != 3:
            raise ValueError("Origin must be a 3D point.")
        if len(matrix) != 9:
            raise ValueError("Matrix must have 9 elements.")
        self.origin = origin  # Origin of the coordinate system
        self.matrix = matrix   # Axes of the coordinate system

class Coordinate:
    def __init__(self, coordinate : list):
        if len(coordinate) != 3:
            raise ValueError("Coordinate must be a 3D point.")
        self.coordinate = coordinate  # 3D coordinate point

class Coordinate_directed(Coordinate):
    def __init__(self, coordinate : list, direction : list):
        super().__init__(coordinate)
        if len(direction) != 3:
            raise ValueError("Direction must be a 3D vector.")
        self.direction = direction  # 3D direction vector

#Transforms a coordinate from one coordinate system to another.
def coordinate_transform(coordinate : Coordinate, CSYS_origin : CoordinateSystem, CSYS_target : CoordinateSystem) -> Coordinate:
    target_basis = np.array(CSYS_target.matrix).reshape(3,3)
    if np.linalg.det(target_basis) == 0:
        raise ValueError("Target coordinate system matrix is singular.")
    trans_to_std = np.array(CSYS_origin.matrix).reshape(3,3)
    trans_to_target = np.linalg.inv(target_basis)
    std_coord = np.dot(trans_to_std, np.array(coordinate.coordinate))  + np.array(CSYS_origin.origin)
    target_coord = np.dot(trans_to_target, std_coord - np.array(CSYS_target.origin))
    return Coordinate(target_coord.tolist())

def coordinate_directed_transform(coordinate : Coordinate_directed, CSYS_origin : CoordinateSystem, CSYS_target : CoordinateSystem) -> Coordinate_directed:
    transformed_coordinate = coordinate_transform(Coordinate(coordinate.coordinate), CSYS_origin, CSYS_target)
    transformed_direction = coordinate_transform(Coordinate(coordinate.direction), CSYS_origin, CSYS_target)
    return Coordinate_directed(transformed_coordinate.coordinate, transformed_direction.coordinate)


'''
Steps and considerations in  the implementation:
1. Define the CoordinateSystem class to represent a 3D coordinate system object in the given format.
   The coordinate system could have been represented as a struct as well,
   but a class provides cleaner error handling, and in a later subexirce the solution will be cleaner with inheritance.
2. Define the Coordinate class to represent a 3D coordinate point.
   Could have been omited and used lists directly, but for reading clarity and error handling, a class is better.
3. Implement the coordinate_transform function to transform a coordinate from one coordinate system to another.
    First implementing it as a transformation to the standard basis and then trasforming to the target basis.
    Used numpy for simplicity of matrix operations.
4. Added error handling for singular matrices where np.linalg.inv would fail.
5. Wrote a test function in a separate file to validate the implementation.
   Transforming a coordinate to a different system and back was a straightforward testing method.
6. Implemented the Coordinate_directed class inheriting from Coordinate to represent directed coordinates.
   This way we avoid code duplication.
7. Implemented the coordinate_directed_transform function to handle directed coordinates.
   It transforms both the coordinate and the direction independently using the coordinate_transform function.
8. Just to be sure, added a test function for directed coordinates as well.


9. In order to make the compiled version of the code result in a smaller executable, I could have avoided using numpy,
    as it is a large library with many dependencies.
    Other alternatives could have been for example using only built-in lists and implementing matrix operations manually.


10. In order to make it run faster, there are several methods we could attempt to gain some speedup,
    but currently I decided to keep the implementation simple.
    My first option would have been adding Numba as it work well with numpy, 
    and its introduction would have been straightforward, though some restructuring would be needed for the best performance.
    JAX is another option for such tasks involving matrices, but it is better for larger numerical computations,
    so I wouldn't choose it for this task.
    Cyton could have been an option as well.
    It is maybe less significant, but if we can assume that the inputs are already validated,
    we could skip the error handling parts.
   
'''
