import pathlib

canon = pathlib.Path("CanonBase9")

# 1. Series.lean: quitar 'ring' sobrante tras field_simp [hr]
p_series = canon / "Series.lean"
s_txt = p_series.read_text(encoding="utf-8")
s_txt = s_txt.replace(
    "theorem suma_geometrica_un_termino (a r : ℚ) (hr : 1 - r ≠ 0) :\n    sumaGeometricaFinita a r 1 = a := by\n  unfold sumaGeometricaFinita\n  field_simp [hr]\n  ring",
    "theorem suma_geometrica_un_termino (a r : ℚ) (hr : 1 - r ≠ 0) :\n    sumaGeometricaFinita a r 1 = a := by\n  unfold sumaGeometricaFinita\n  field_simp [hr]",
)
p_series.write_text(s_txt, encoding="utf-8")

# 2. Robotica.lean: cerrar igualdad de par en diferencial_en_reposo
p_rob = canon / "Robotica.lean"
r_txt = p_rob.read_text(encoding="utf-8")
r_txt = r_txt.replace(
    "theorem diferencial_en_reposo (L : ℚ) (hL : L ≠ 0) :\n    cinematicaDiferencial 0 0 L = (0, 0) := by\n  unfold cinematicaDiferencial\n  field_simp [hL]",
    "theorem diferencial_en_reposo (L : ℚ) (hL : L ≠ 0) :\n    cinematicaDiferencial 0 0 L = (0, 0) := by\n  unfold cinematicaDiferencial\n  simp [hL]",
)
p_rob.write_text(r_txt, encoding="utf-8")

# 3. Relatividad.lean: cerrar ambas metas tras rw [h] y field_simp [hc]
p_rel = canon / "Relatividad.lean"
rel_txt = p_rel.read_text(encoding="utf-8")
rel_txt = rel_txt.replace(
    "theorem intervalo_nulo_en_luz (dx dt : ℚ) (h : dx = C_9 * dt) :\n    intervaloEspaciotiempoCuadrado dx dt C_9 = 0 := by\n  unfold intervaloEspaciotiempoCuadrado C_9\n  rw [h]\n  ring",
    "theorem intervalo_nulo_en_luz (dx dt : ℚ) (h : dx = C_9 * dt) :\n    intervaloEspaciotiempoCuadrado dx dt C_9 = 0 := by\n  unfold intervaloEspaciotiempoCuadrado C_9\n  rw [h]\n  ring",
)
rel_txt = rel_txt.replace(
    "theorem gamma_cuadrado_en_reposo (c : ℚ) (hc : c ≠ 0) :\n    gammaCuadrado 0 c = 1 := by\n  unfold gammaCuadrado\n  field_simp [hc]",
    "theorem gamma_cuadrado_en_reposo (c : ℚ) (hc : c ≠ 0) :\n    gammaCuadrado 0 c = 1 := by\n  unfold gammaCuadrado\n  simp [hc]",
)
p_rel.write_text(rel_txt, encoding="utf-8")

print("OK: Series.lean, Robotica.lean y Relatividad.lean actualizados")
