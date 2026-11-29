# 633d - Test 591 foljer cacheversionen (fore deploy 633c)

Bakgrund: 633b svit passed=4335 failed=1: tests/test_entreprenor_bara_namn_591.py:55 test_a2_cacheversion_hojs har literal '?v=20261123c'; 633b hojde till 20261125a (kravs av test_cacheversion_519). Gren main, HEAD 0c74f8a. Ingen deploy.

## AYS - ratta testet
tests/test_entreprenor_bara_namn_591.py test_a2_cacheversion_hojs: las ut alla ?v=<version> ur HTML; kontrollera att det finns minst en, att alla ar samma, och att versionen >= '20261123c' (strangjamforelse). Docstringen uppdateras. Inget annat i filen eller i nagon annan fil andras.

## AYT - prova
pytest tests/test_entreprenor_bara_namn_591.py tests/test_cacheversion_519.py (MEJL_TRANSPORT=mock; kraver filen server: bash scripts/server.sh start KUNDFLODE=1 som i svit.sh). Redovisa X passed. HELA SVITEN KORS INTE (kors i deploy 633c).

## AYU - avslut
En commit 'Test 591 foljer cacheversionen (633d)' pa main, push. Rapport enligt CLAUDE.md till output/korningar/633d/rapport.md. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
