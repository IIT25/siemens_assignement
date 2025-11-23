from problem2 import *

def coordinate_transform_test():
    # Define the original coordinate system
    CSYS_origin = CoordinateSystem(
        origin=[1, 1, 1],
        matrix=[1, 0, 0, 0, 1, 0, 0, 0, 1]
    )

    # Define the target coordinate system
    CSYS_target = CoordinateSystem(
        origin=[4, 6, 7],
        matrix=[0, -1, 0, 1, 0, 0, 0, 0, 2]
    )

    # Coordinate to be transformed
    coord = Coordinate([3, 4, 5])

    c = coordinate_transform(coord, 
    CoordinateSystem(origin=[0,0,0], matrix=[2,0,0,0,2,0,0,0,2]), 
    CoordinateSystem(origin=[1,2,3], matrix=[0,-1,0,1,0,0,0,0,2]))
    transformed_coord = coordinate_transform(c, CoordinateSystem(origin=[1,2,3], matrix=[0,-1,0,1,0,0,0,0,2])
                     ,CoordinateSystem(origin=[0,0,0], matrix=[2,0,0,0,2,0, 0,0,2]))

    # Assert the result
    assert transformed_coord.coordinate == coord.coordinate, f"Expected {coord}, but got {transformed_coord}"

def coordinate_directed_transform_test():
    # Define the original coordinate system
    CSYS_origin = CoordinateSystem(
        origin=[0, 0, 0],
        matrix=[1, 0, 0, 0, 1, 0, 0, 0, 1]
    )

    # Define the target coordinate system
    CSYS_target = CoordinateSystem(
        origin=[1, 1, 1],
        matrix=[0, -1, 0, 1, 0, 0, 0, 0, 2]
    )

    # Directed coordinate to be transformed
    coord_dir = Coordinate_directed(coordinate=[2, 3, 4], direction=[1, 0, 0])

    transformed_coord_dir = coordinate_directed_transform(coord_dir, CSYS_origin, CSYS_target)
    reverted_coord_dir = coordinate_directed_transform(transformed_coord_dir, CSYS_target, CSYS_origin)

    # Assert the result
    assert reverted_coord_dir.coordinate == coord_dir.coordinate, f"Expected coordinate {coord_dir.coordinate}, but got {reverted_coord_dir.coordinate}"
    assert reverted_coord_dir.direction == coord_dir.direction, f"Expected direction {coord_dir.direction}, but got {reverted_coord_dir.direction}" 
if __name__ == "__main__":
    coordinate_transform_test()
    coordinate_directed_transform_test()
    print("Tests passed")