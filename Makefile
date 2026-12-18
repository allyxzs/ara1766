.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1766 demo
grafico:
	./bin/ara1766 grafico assets/grafico.svg
serve:
	./bin/ara1766 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1766 grafico /tmp/ara1766-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1766-grafico-check.svg
	./bin/ara1766 demo > /dev/null
	./bin/ara1766 log exemplo/sessoes.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
