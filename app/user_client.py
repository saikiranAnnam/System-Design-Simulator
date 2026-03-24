# app/user_client.py 
# client doesnt need to know the where the server lives, how db works and how cache works.
# client only knows domain, route and request type

from app.request import Request

class UserClient:
    def __init__(self, client_type: str, dns_resolver):
        self.client_type = client_type,
        self.dns_resolver = dns_resolver

    def get_user(self, domain: str, user_id: int):
        request = Request(
            method="GET",
            domain=domain,
            path=f"/user/{user_id}",
            client_type=self.client_type
        )

        service = self.dns_resolver.resolve(domain)
        if service is None:
            raise ValueError(f"Domain ${domain} could not be resolved")
        
        return service.handle_request(request)
        