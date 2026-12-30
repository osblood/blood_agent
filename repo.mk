# blood_agent: it calls hero_router, blood_office and blood_communicator, with clients made from their schemas.
##@ blood_agent
.PHONY: clients
clients: ## Make the api.blood of models, office and messenger again, from the checkouts beside this one
	@scripts/clients.py
