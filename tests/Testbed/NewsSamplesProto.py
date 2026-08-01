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

from ibapi.protobuf.HistoricalNewsRequest_pb2 import HistoricalNewsRequest as HistoricalNewsRequestProto
from datetime import datetime, timedelta

class NewsSamplesProto:

    @staticmethod
    def HistoricalNewsRequestWithEndTime(reqId: int) -> HistoricalNewsRequestProto:
        #! [historical_news_request_with_end_time]
        historicalNewsRequestProto = HistoricalNewsRequestProto()
        historicalNewsRequestProto.reqId = reqId
        historicalNewsRequestProto.conId = 8314
        historicalNewsRequestProto.providerCodes = "BRFUPDN+BRFG"
        date_10_days_ago = datetime.now() - timedelta(days=10)
        historicalNewsRequestProto.endDateTime = date_10_days_ago.strftime("%Y-%m-%d %H:%M:%S.0")
        historicalNewsRequestProto.totalResults = 10
        #! [historical_news_request_with_end_time]
        return historicalNewsRequestProto

    @staticmethod
    def HistoricalNewsRequestWithStartTime(reqId: int) -> HistoricalNewsRequestProto:
        #! [historical_news_request_with_start_time]
        historicalNewsRequestProto = HistoricalNewsRequestProto()
        historicalNewsRequestProto.reqId = reqId
        historicalNewsRequestProto.conId = 8314
        historicalNewsRequestProto.providerCodes = "BRFUPDN+BRFG"
        date_10_days_ago = datetime.now() - timedelta(days=10)
        historicalNewsRequestProto.startDateTime = date_10_days_ago.strftime("%Y-%m-%d %H:%M:%S.0")
        historicalNewsRequestProto.totalResults = 10
        #! [historical_news_request_with_start_time]
        return historicalNewsRequestProto

def Test():
    from ibapi.utils import ExerciseStaticMethods
    ExerciseStaticMethods(NewsSamplesProto)

if "__main__" == __name__:
    Test()

