"""
Python Testbed

Copyright (C) 2013-2026  Interactive Brokers LLC

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program. If not, see <https://www.gnu.org/licenses/>.
"""

from ibapi.protobuf.MarketDataRequest_pb2 import MarketDataRequest as MarketDataRequestProto
from ibapi.protobuf.CancelMarketData_pb2 import CancelMarketData as CancelMarketDataProto
from ibapi.protobuf.Contract_pb2 import Contract as ContractProto

class MarketDataSamplesProto:

    @staticmethod
    def OddLotBidAskQuotesRequest(reqId: int, contract: ContractProto) -> MarketDataRequestProto:
        #! [odd_lot_bid_ask_quotes_request]
        marketDataRequestProto = MarketDataRequestProto()
        marketDataRequestProto.reqId = reqId
        marketDataRequestProto.contract.CopyFrom(contract)
        marketDataRequestProto.genericTickList = "787"
        #! [odd_lot_bid_ask_quotes_request]
        return marketDataRequestProto

    @staticmethod
    def RegulatorySnapshotRequest(reqId: int, contract: ContractProto) -> MarketDataRequestProto:
        #! [regulatory_snapshot_request]
        marketDataRequestProto = MarketDataRequestProto()
        marketDataRequestProto.reqId = reqId
        marketDataRequestProto.contract.CopyFrom(contract)
        marketDataRequestProto.regulatorySnapshot = True
        #! [regulatory_snapshot_request]
        return marketDataRequestProto

    @staticmethod
    def CancelMarketDataRequest(reqId: int) -> CancelMarketDataProto:
        #! [cancel_market_data_request]
        cancelMarketDataProto = CancelMarketDataProto()
        cancelMarketDataProto.reqId = reqId
        #! [cancel_market_data_request]
        return cancelMarketDataProto

def Test():
    from ibapi.utils import ExerciseStaticMethods
    ExerciseStaticMethods(MarketDataSamplesProto)

if "__main__" == __name__:
    Test()
