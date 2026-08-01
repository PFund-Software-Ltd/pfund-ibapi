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

from ibapi.protobuf.Contract_pb2 import Contract as ContractProto

class ContractSamplesProto:

    @staticmethod
    def IBMStockAtSmart() -> ContractProto:
        #! [IBM_stock_at_smart]
        contract = ContractProto()
        contract.symbol = "IBM"
        contract.secType = "STK"
        contract.exchange = "SMART"
        contract.currency = "USD"
        #! [IBM_stock_at_smart]
        return contract

    @staticmethod
    def MSFTStockAtSmart() -> ContractProto:
        #! [MSFT_stock_at_smart]
        contract = ContractProto()
        contract.symbol = "MSFT"
        contract.secType = "STK"
        contract.exchange = "SMART"
        contract.currency = "USD"
        #! [MSFT_stock_at_smart]
        return contract

def Test():
    from ibapi.utils import ExerciseStaticMethods
    ExerciseStaticMethods(ContractSamplesProto)

if "__main__" == __name__:
    Test()

