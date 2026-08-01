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

from ibapi.protobuf.UpdateConfigRequest_pb2 import UpdateConfigRequest as UpdateConfigRequestProto
from ibapi.protobuf.ApiConfig_pb2 import ApiConfig as ApiConfigProto
from ibapi.protobuf.ApiSettingsConfig_pb2 import ApiSettingsConfig as ApiSettingsConfigProto
from ibapi.protobuf.OrdersConfig_pb2 import OrdersConfig as OrdersConfigProto
from ibapi.protobuf.OrdersSmartRoutingConfig_pb2 import OrdersSmartRoutingConfig as OrdersSmartRoutingConfigProto
from ibapi.protobuf.MessageConfig_pb2 import MessageConfig as MessageConfigProto
from ibapi.protobuf.UpdateConfigWarning_pb2 import UpdateConfigWarning as UpdateConfigWarningProto

class ConfigSamples:

    @staticmethod
    def UpdateConfigApiSettings(reqId: int) -> UpdateConfigRequestProto:
        #! [UpdateApiSettingsConfig]
        updateConfigRequestProto = UpdateConfigRequestProto()
        apiConfigProto = ApiConfigProto()
        apiSettingsConfigProto = ApiSettingsConfigProto()
        apiSettingsConfigProto.totalQuantityForMutualFunds = True
        apiSettingsConfigProto.downloadOpenOrdersOnConnection = True
        apiSettingsConfigProto.includeVirtualFxPositions = True
        apiSettingsConfigProto.prepareDailyPnL = True
        apiSettingsConfigProto.sendStatusUpdatesForVolatilityOrders = True
        apiSettingsConfigProto.encodeApiMessages = "osCodePage"
        apiSettingsConfigProto.socketPort = 7497
        apiSettingsConfigProto.useNegativeAutoRange = True
        apiSettingsConfigProto.createApiMessageLogFile = True
        apiSettingsConfigProto.includeMarketDataInLogFile = True
        apiSettingsConfigProto.exposeTradingScheduleToApi = True
        apiSettingsConfigProto.splitInsuredDepositFromCashBalance = True
        apiSettingsConfigProto.sendZeroPositionsForTodayOnly = True
        apiSettingsConfigProto.useAccountGroupsWithAllocationMethods = True
        apiSettingsConfigProto.loggingLevel = "error"
        apiSettingsConfigProto.masterClientId = 3
        apiSettingsConfigProto.bulkDataTimeout = 25
        apiSettingsConfigProto.componentExchSeparator = "#"
        apiSettingsConfigProto.roundAccountValuesToNearestWholeNumber = True
        apiSettingsConfigProto.showAdvancedOrderRejectInUi = True
        apiSettingsConfigProto.rejectMessagesAboveMaxRate = True
        apiSettingsConfigProto.maintainConnectionOnIncorrectFields = True
        apiSettingsConfigProto.compatibilityModeNasdaqStocks = True
        apiSettingsConfigProto.sendInstrumentTimezone = "utc"
        apiSettingsConfigProto.sendForexDataInCompatibilityMode = True
        apiSettingsConfigProto.maintainAndResubmitOrdersOnReconnect = True
        apiSettingsConfigProto.historicalDataMaxSize = 4
        apiSettingsConfigProto.autoReportNettingEventContractTrades = True
        apiSettingsConfigProto.optionExerciseRequestType = "final"
        apiSettingsConfigProto.trustedIPs.append("127.0.0.1")
        
        apiConfigProto.settings.CopyFrom(apiSettingsConfigProto)
        updateConfigRequestProto.reqId = reqId
        updateConfigRequestProto.api.CopyFrom(apiConfigProto)
        #! [UpdateApiSettingsConfig]
        return updateConfigRequestProto

    @staticmethod
    def UpdateOrdersConfig(reqId: int) -> UpdateConfigRequestProto:
        #! [UpdateOrderConfig]
        updateConfigRequestProto = UpdateConfigRequestProto()
        ordersConfigProto = OrdersConfigProto()
        ordersSmartRoutingConfigProto = OrdersSmartRoutingConfigProto()
        ordersSmartRoutingConfigProto.seekPriceImprovement = True
        ordersSmartRoutingConfigProto.doNotRouteToDarkPools = True
        ordersConfigProto.smartRouting.CopyFrom(ordersSmartRoutingConfigProto)
        updateConfigRequestProto.reqId = reqId
        updateConfigRequestProto.orders.CopyFrom(ordersConfigProto)
        #! [UpdateOrderConfig]
        return updateConfigRequestProto

    @staticmethod
    def UpdateMessageConfigConfirmMandatoryCapPriceAccepted(reqId: int) -> UpdateConfigRequestProto:
        #! [UpdateMessageConfigConfirmMandatoryCapPriceAccepted]
        updateConfigRequestProto = UpdateConfigRequestProto()
        messageConfigProto = MessageConfigProto()
        messageConfigProto.id = 131
        messageConfigProto.enabled = False
        updateConfigRequestProto.reqId = reqId
        updateConfigRequestProto.messages.append(messageConfigProto)
        updateConfigWarningProto = UpdateConfigWarningProto()
        updateConfigWarningProto.messageId = 131
        updateConfigRequestProto.acceptedWarnings.append(updateConfigWarningProto)
        #! [UpdateMessageConfigConfirmMandatoryCapPriceAccepted]
        return updateConfigRequestProto

    @staticmethod
    def UpdateConfigOrderIdReset(reqId: int) -> UpdateConfigRequestProto:
        #! [ UpdateConfigOrderIdReset]
        updateConfigRequestProto = UpdateConfigRequestProto()
        updateConfigRequestProto.reqId = reqId
        updateConfigRequestProto.resetAPIOrderSequence = True
        #! [ UpdateConfigOrderIdReset]
        return updateConfigRequestProto


def Test():
    from ibapi.utils import ExerciseStaticMethods
    ExerciseStaticMethods(ConfigSamples)

if "__main__" == __name__:
    Test()
       