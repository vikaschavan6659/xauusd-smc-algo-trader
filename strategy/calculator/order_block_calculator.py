class OrderBlockCalculator:

    @staticmethod
    def get_middle(high: float, low: float):

        return round((high + low) / 2, 3)

    @staticmethod
    def get_buffer(point: float, buffer_points: int):

        return round(point * buffer_points, 3)