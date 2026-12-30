# blood_agent: it calls hero_router and blood_office, with clients made from their schemas.
##@ blood_agent
.PHONY: clients
clients: ## Make the api.blood of models and office again, from the checkouts beside this one
	@scripts/clients.py
