from streamparse import Topology, Grouping
from spouts.binance_spout import BinanceSpout
from bolts.moving_avg_bolt import MovingAvgBolt

class CryptoTopology(Topology):
    binance_spout = BinanceSpout.spec()
    ma_bolt = MovingAvgBolt.spec(inputs={binance_spout: Grouping.SHUFFLE}, par=1)

