# blood_agent: it calls hero_router, blood_office and blood_communicator, with clients made from their schemas.
# The program is hagent (server/): the server and the command line. The service keeps the name blood_agent.
NAME     = hagent
CONTRACT = blood_agent

##@ blood_agent
.PHONY: clients
clients: ## Make the api.blood of models, office and messenger again, from the checkouts beside this one
	@scripts/clients.py

.PHONY: manual
manual: ## Build the manual for people: ebook/blood-agent-ebook.html
	@hdocs build docs/blood_agent_manual -f ebook --strict -o ebook --output-name blood-agent
