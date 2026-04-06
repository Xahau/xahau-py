import json
from xahau.clients import JsonRpcClient
from xahau.models.requests import ServerDefinitions

client = JsonRpcClient("http://localhost:5205")
response = client.request(ServerDefinitions())
# save to file
with open("xahau/core/binarycodec/definitions/definitions.json", "w") as f:
    ordered_response = {
        "TYPES": response.result["TYPES"],
        "LEDGER_ENTRY_TYPES": response.result["LEDGER_ENTRY_TYPES"],
        "FIELDS": response.result["FIELDS"],
        "TRANSACTION_RESULTS": response.result["TRANSACTION_RESULTS"],
        "TRANSACTION_TYPES": response.result["TRANSACTION_TYPES"],
        "TRANSACTION_FLAGS": response.result["TRANSACTION_FLAGS"],
        "TRANSACTION_FLAGS_INDICES": response.result["TRANSACTION_FLAGS_INDICES"],
    }
    f.write(json.dumps(ordered_response, indent=2))
