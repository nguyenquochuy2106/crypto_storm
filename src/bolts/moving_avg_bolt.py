from collections import deque
from streamparse.bolt import Bolt

class MovingAvgBolt(Bolt):
    outputs = ['symbol', 'price', 'timestamp_ms', 'ma']

    def initialize(self, conf, ctx):
        self.window_size = 10
        self.window = deque(maxlen=self.window_size)
        self.count = 0

    def process(self, tup):
        symbol, price, ts = tup.values
        self.window.append(float(price))
        self.count += 1
        ma = sum(self.window) / len(self.window)
        if self.count % 10 == 0:
            self.log(f"{symbol} price={price} ma({len(self.window)})={ma:.2f}")
        self.emit([symbol, price, ts, ma])
        self.ack(tup)
