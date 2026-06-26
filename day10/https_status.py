def http_status(status_code):
    match status_code:
        case 400:
            return "Successfully created"
        case 401:
            return "Bad request"
        case 402:
            return "Payment required"
        case 403:
            return "Forbidden"
        case 404:
            return "Not found"
        case _:
            return "Something's wrong with the internet"
        
print("http_status(400) = ", http_status(400))
print("http_status(401) = ", http_status(401))
print("http_status(402) = ", http_status(402))
print("http_status(403) = ", http_status(403))
print("http_status(404) = ", http_status(404))