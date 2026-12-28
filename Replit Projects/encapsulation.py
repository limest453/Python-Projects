class Colour: 
    def __init__( self, r,g,b): 
        self._r = r 
        self._g = g 
        self._b = b 
 
    def __abs__( self ): 
        return int((self._r + self._g + self._b)/3) 
 
    @property 
    def r(self): 
        return self._r 
 
    @r.setter 
    def r(self, value): 
        if 0 > value or value > 255: 
             raise ValueError('r component is out of range - must be between 0 and 255 inclusive') 
        self._r = value

