
##################

class LEDMatrixPainter():

    BLACK = (0, 0, 0)
    pixels = [BLACK] * 64

    @classmethod
    def draw_pixel(cls, x, y, color):
        cls.pixels[y * 8 + x] = color

    @classmethod
    def draw_pixels(cls, color_list):
        if 0 < len(color_list) <= 64:
            for i in range(len(color_list)):
                cls.pixels[i] = color_list[i]
    
 