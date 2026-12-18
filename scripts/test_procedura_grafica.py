"""Verifica il pacchetto destinato ai docenti senza importare i programmi ausiliari."""
import io
import json
from pathlib import Path
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "preparazione-corsi"
FASI = ("regia-corso", "scalette", "redazione", "controlli")


class ProceduraGrafica(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        blob = io.BytesIO()
        with ZipFile(blob, "w") as archive:
            for file in PLUGIN.rglob("*"):
                if file.is_file() and "__pycache__" not in file.parts:
                    archive.write(file, file.relative_to(PLUGIN))
            archive.write(ROOT / "LICENSE", "LICENSE")
        with ZipFile(blob) as archive:
            cls.files = {name: archive.read(name) for name in archive.namelist()}

    def skill(self, name):
        return self.files[f"skills/{name}/SKILL.md"].decode("utf-8")

    def test_pacchetto_autonomo(self):
        manifest = json.loads(self.files[".claude-plugin/plugin.json"])
        self.assertEqual(manifest["name"], "preparazione-corsi")
        self.assertFalse({"hooks", "mcpServers"} & manifest.keys())
        self.assertEqual(sum(f.endswith("/SKILL.md") for f in self.files), 10)
        for file in self.files:
            self.assertNotIn(Path(file).name, {"classify_topic.py", "validate_deck.py",
                                              "piano_grafico.py", "check_pptx.py", "deck.schema.json"})
        self.assertIn("skills/redazione/references/profili.json", self.files)

    def test_assenza_invocazioni(self):
        for name, blob in self.files.items():
            if name.endswith(".md"):
                with self.subTest(file=name):
                    self.assertNotRegex(blob.decode("utf-8"),
                        r"(?i)(classify_topic|validate_deck|piano_grafico|check_pptx)\.py|python3\s+\S*scripts/|jsonschema")

    def test_nessun_tentativo_preventivo(self):
        for fase in FASI:
            with self.subTest(fase=fase):
                text = self.skill(fase)
                self.assertIn("Non cercarli, non provarli e non chiedere permessi", text)
                self.assertIn("senza ritentare", text)
                self.assertIn("verifica manuale documentata", text)

    def test_percorso_diretto(self):
        self.assertIn("individua manualmente", self.skill("scalette"))
        self.assertIn("Non occorre trascrivere la lezione in JSON", self.skill("redazione"))
        self.assertIn("Crea il file con `pptx`", self.skill("redazione"))
        self.assertIn("ogni anteprima", self.skill("redazione"))
        self.assertIn("riscontro visivo", self.skill("controlli"))
        self.assertIn("un requisito obbligatorio resta da verificare", self.skill("controlli"))
        self.assertIn("L’assenza dei programmi facoltativi non è un rilievo", self.skill("controlli"))
        self.assertIn("verificare che il JSON sia valido", self.skill("controlli"))


if __name__ == "__main__":
    unittest.main()
