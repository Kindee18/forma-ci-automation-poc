.PHONY: test audit help

help:
	@echo "Forma.ai CI/CD Orchestrator: High-Velocity Monitoring"
	@echo ""
	@echo "Usage:"
	@echo "  make audit    Run the automated CI/CD pipeline health check (simulation)"
	@echo "  make test     Run unit tests for the pipeline monitor"

audit:
	@echo "[START] Starting CI/CD Health Audit..."
	@python3 src/main.py

test:
	@echo "[SETUP] Running verification tests..."
	@python3 -m pytest tests/
