"""Generate self-contained interactive HTML artifacts for Hermes GUI and web routes."""

from typing import Optional

VALID_FORM_TYPES = ("hub", "meal", "recipe", "ingredient", "workout", "exercise", "progress", "summary")


def generate_html(form_type: Optional[str] = "hub") -> str:
    """Generate self-contained interactive HTML artifact.

    Args:
        form_type: One of 'hub', 'meal', 'recipe', 'ingredient', 'workout', 'summary'.
                   Defaults to 'hub'. If a specific form type is chosen, that tab is activated.

    Returns:
        Full HTML5 document string with embedded CSS and vanilla JS.
    """
    active_tab = form_type.lower() if form_type and form_type.lower() in VALID_FORM_TYPES else "hub"
    if active_tab == "hub":
        active_tab = "meal"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#0f172a">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <title>Fitness AI - Hermes Hub</title>
  <link rel="manifest" href="/manifest.webmanifest">
  <link rel="icon" type="image/x-icon" href="/favicon.ico?v=2">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png?v=2">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v=2">
  <style>
    :root {{
      --bg: #0f172a;
      --card-bg: #1e293b;
      --border: #334155;
      --text: #f8fafc;
      --text-muted: #94a3b8;
      --primary: #10b981;
      --primary-hover: #059669;
      --cyan: #06b6d4;
      --danger: #ef4444;
      --warning: #f59e0b;
      --input-bg: #0f172a;
      --radius: 10px;
      /* Typography — readability variant 2 */
      --font-body: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      --fs-xs: calc(0.8125rem * var(--fs-scale));  /* 13px — floor: nothing smaller */
      --fs-sm: calc(0.875rem * var(--fs-scale));   /* 14px — badges, sub-labels */
      --fs-md: calc(0.9375rem * var(--fs-scale));  /* 15px — labels, small buttons */
      --fs-lg: calc(1.0625rem * var(--fs-scale));  /* 17px — tables, tabs, items */
      --fs-base: calc(1.0625rem * var(--fs-scale));/* 17px — inputs, buttons, body text */
      --fs-xl: calc(1.25rem * var(--fs-scale));    /* 20px — section headings, brand */
      --fs-2xl: calc(1.5rem * var(--fs-scale));    /* 24px — page headings */
      --leading-body: 1.6;
      --leading-tight: 1.25;
      /* Mobile type scale: 1rem is pinned to 16px on <html>; this factor trims
         text down on small screens so the desktop size doesn't overflow. */
      --fs-scale: 1;
    }}

    /* Pin rem to 16px: mobile browsers inflate the root font-size (16–18px)
       for legibility, which inflated every rem-based token on phones. */
    html {{ font-size: 16px; }}

    /* Small screens: trim type ~7% so the larger scale still fits. */
    @media (max-width: 640px) {{
      :root {{ --fs-scale: 0.93; }}
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: var(--font-body);
    }}

    body {{
      background-color: var(--bg);
      color: var(--text);
      padding: 16px;
      display: flex;
      justify-content: center;
      min-height: 100vh;
      font-size: var(--fs-base);
      line-height: var(--leading-body);
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
      text-rendering: optimizeLegibility;
      font-feature-settings: "kern" 1;
    }}

    .container {{
      width: 100%;
      max-width: 820px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}

    .nav-tabs {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      background: var(--card-bg);
      padding: 8px;
      border: 1px solid var(--border);
      border-radius: var(--radius);
    }}

    .tab-btn {{
      flex: 1 1 auto;
      min-width: 110px;
      padding: 10px 14px;
      background: transparent;
      border: 1px solid transparent;
      border-radius: 6px;
      color: var(--text-muted);
      font-size: var(--fs-lg);
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: all 0.2s ease;
    }}

    .tab-btn:hover {{
      color: var(--text);
      background: #33415555;
    }}

    .tab-btn.active {{
      background: var(--primary);
      color: #042f2e;
    }}

    .tab-content {{
      display: none;
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 20px;
    }}

    .tab-content.active {{
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}

    h2 {{
      font-size: var(--fs-2xl);
      color: var(--cyan);
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .form-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 12px;
    }}

    .form-group {{
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}

    label {{
      font-size: var(--fs-md);
      font-weight: 600;
      color: var(--text-muted);
    }}

    input, select, textarea {{
      background: var(--input-bg);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 10px 12px;
      border-radius: 6px;
      font-size: var(--fs-base);
      outline: none;
    }}

    input:focus, select:focus, textarea:focus {{
      border-color: var(--primary);
    }}

    .btn {{
      padding: 11px 18px;
      background: var(--primary);
      color: #042f2e;
      border: none;
      border-radius: 6px;
      font-weight: 700;
      font-size: var(--fs-base);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: background 0.2s;
    }}

    .btn:hover {{
      background: var(--primary-hover);
    }}

    .btn-secondary {{
      background: #334155;
      color: var(--text);
    }}

    .btn-secondary:hover {{
      background: #475569;
    }}

    .btn-danger {{
      background: var(--danger);
      color: #fff;
    }}

    .btn-sm {{
      padding: 6px 10px;
      font-size: var(--fs-md);
    }}

    .table-container {{
      overflow-x: auto;
      margin-top: 8px;
    }}

    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: var(--fs-lg);
      line-height: 1.4;
      font-variant-numeric: tabular-nums;
    }}

    th, td {{
      padding: 8px 10px;
      text-align: left;
      border-bottom: 1px solid var(--border);
    }}

    th {{
      color: var(--text-muted);
      font-weight: 600;
    }}

    #exercises-catalog-table {{
      font-size: var(--fs-base);
      min-width: 640px;
    }}

    #exercises-catalog-table th,
    #exercises-catalog-table td {{
      padding: 8px 10px;
      vertical-align: middle;
    }}

    #exercises-catalog-table .badge {{
      font-size: var(--fs-xs);
      padding: 2px 6px;
    }}

    #ingredients-catalog-table td:nth-child(7),
    #supplements-catalog-table td:nth-child(2),
    #supplements-catalog-table td:nth-child(7),
    #recipes-catalog-table td:nth-child(5) {{
      white-space: nowrap;
    }}

    .ac-list {{
      position: fixed;
      z-index: 999;
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      max-height: 220px;
      overflow-y: auto;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
      display: none;
    }}

    .ac-item {{
      padding: 7px 10px;
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      font-size: var(--fs-lg);
      line-height: 1.4;
      color: var(--text);
      border-bottom: 1px solid rgba(51, 65, 85, 0.4);
    }}

    .ac-item:last-child {{
      border-bottom: none;
    }}

    .ac-item:hover, .ac-item.active {{
      background: #334155;
    }}

    .ac-sub {{
      font-size: var(--fs-sm);
      color: var(--text-muted);
      white-space: nowrap;
    }}

    .badge {{
      display: inline-block;
      padding: 2px 8px;
      border-radius: 12px;
      font-size: var(--fs-sm);
      font-weight: 700;
    }}

    .badge-ok {{ background: #064e3b; color: #6ee7b7; }}
    .badge-info {{ background: #164e63; color: #67e8f9; }}
    .badge-danger {{ background: #7f1d1d; color: #fca5a5; }}
    .badge-warning {{ background: #78350f; color: #fde68a; }}

    .macro-preview {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));
      gap: 8px;
      background: var(--input-bg);
      padding: 12px;
      border-radius: 6px;
      border: 1px solid var(--border);
    }}

    .macro-stat {{
      text-align: center;
    }}

    .macro-val {{
      font-size: var(--fs-xl);
      font-weight: 700;
      color: var(--primary);
      font-variant-numeric: tabular-nums;
    }}

    .macro-lbl {{
      font-size: var(--fs-sm);
      color: var(--text-muted);
      text-transform: uppercase;
    }}

    .result-box {{
      display: none;
      padding: 14px;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: #022c22;
      color: #a7f3d0;
      font-size: var(--fs-lg);
      flex-direction: column;
      gap: 8px;
    }}

    .copy-area {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: #0f172a;
      padding: 8px 12px;
      border-radius: 4px;
      font-family: monospace;
      font-size: var(--fs-md);
      color: #94a3b8;
      overflow-x: auto;
    }}

    .progress-metric-pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }}

    .progress-pill {{
      padding: 6px 12px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--input-bg);
      color: var(--text-muted);
      font-size: var(--fs-sm);
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s ease;
    }}

    .progress-pill:hover {{
      color: var(--text);
      border-color: var(--cyan);
    }}

    .progress-pill.active {{
      background: var(--primary);
      border-color: var(--primary);
      color: #042f2e;
    }}

    .progress-chart-wrap {{
      background: var(--input-bg);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 14px;
    }}

    .progress-svg {{
      width: 100%;
      height: auto;
      display: block;
      overflow: visible;
    }}

    .progress-point-hit {{
      cursor: pointer;
    }}

    .progress-detail-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
      gap: 8px;
    }}

    .progress-detail-card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 10px;
      text-align: center;
    }}
  </style>
</head>
<body>
  <div class="container">
    <!-- Navigation Tabs -->
    <nav class="nav-tabs" role="tablist">
      <button class="tab-btn {'active' if active_tab == 'meal' else ''}" data-tab="meal" onclick="switchTab('meal')">🥗 Comidas</button>
      <button class="tab-btn {'active' if active_tab == 'recipe' else ''}" data-tab="recipe" onclick="switchTab('recipe')">🍲 Recetas</button>
      <button class="tab-btn {'active' if active_tab == 'ingredient' else ''}" data-tab="ingredient" onclick="switchTab('ingredient')">🥑 Ingredientes</button>
      <button class="tab-btn {'active' if active_tab == 'workout' else ''}" data-tab="workout" onclick="switchTab('workout')">🏋️ Entrenamientos</button>
      <button class="tab-btn {'active' if active_tab == 'exercise' else ''}" data-tab="exercise" onclick="switchTab('exercise')">💪 Ejercicios</button>
      <button class="tab-btn {'active' if active_tab == 'progress' else ''}" data-tab="progress" onclick="switchTab('progress')">📈 Progreso</button>
      <button class="tab-btn {'active' if active_tab == 'summary' else ''}" data-tab="summary" onclick="switchTab('summary')">📊 Resumen</button>
    </nav>

    <!-- TAB 1: MEAL LOGGER -->
    <section id="tab-meal" class="tab-content {'active' if active_tab == 'meal' else ''}">
      <h2>🥗 Registrar Comida</h2>
      <form id="form-meal" onsubmit="submitMeal(event)">
        <div class="form-grid">
          <div class="form-group">
            <label for="meal-date">Fecha</label>
            <input type="date" id="meal-date" required onclick="this.showPicker && this.showPicker()">
          </div>
          <div class="form-group">
            <label for="meal-eating-type">Tipo de Comida</label>
            <select id="meal-eating-type">
              <option value="tentempie" selected>🥪 Tentempié</option>
              <option value="desayuno">☕ Desayuno</option>
              <option value="comida">🍲 Comida</option>
              <option value="merienda">🍎 Merienda</option>
              <option value="cena">🥗 Cena</option>
            </select>
          </div>
          <div class="form-group">
            <label for="meal-item-type">Tipo de Alimento</label>
            <select id="meal-item-type" onchange="onMealItemTypeChange()">
              <option value="ingredient">Ingrediente</option>
              <option value="recipe">Receta</option>
            </select>
          </div>
          <div class="form-group">
            <label for="meal-item">Nombre (ej: Arroz, Pechuga, Bowl)</label>
            <input type="text" id="meal-item" list="meal-items-datalist" autocomplete="off" required placeholder="Buscar o escribir alimento..." oninput="onMealItemInput()">
            <datalist id="meal-items-datalist"></datalist>
          </div>
          <div class="form-group">
            <label for="meal-qty">Cantidad</label>
            <input type="number" id="meal-qty" step="any" min="0.1" required placeholder="100">
          </div>
          <div class="form-group">
            <label for="meal-unit">Unidad</label>
            <select id="meal-unit">
              <option value="gr">Gramos (gr)</option>
              <option value="ml">Mililitros (ml)</option>
              <option value="u">Unidades (u)</option>
            </select>
          </div>
        </div>
        <div style="margin-top: 14px; display: flex; gap: 8px;">
          <button type="submit" class="btn">Registrar Ingesta</button>
        </div>
      </form>
      <div id="meal-result" class="result-box"></div>
    </section>

    <!-- TAB 2: RECIPE BUILDER -->
    <section id="tab-recipe" class="tab-content {'active' if active_tab == 'recipe' else ''}">
      <div id="recipe-edit-banner" style="display: none; background: #1e3a8a; color: #bfdbfe; padding: 10px 14px; border-radius: 6px; margin-bottom: 12px; align-items: center; justify-content: space-between;">
        <span>✏️ Modo edición: <strong id="recipe-edit-label"></strong> (ID: <span id="recipe-edit-id"></span>)</span>
        <button type="button" class="btn btn-secondary btn-sm" onclick="cancelEditRecipe()">Cancelar Edición</button>
      </div>

      <h2>🍲 Constructor de Recetas</h2>
      <form id="form-recipe" onsubmit="submitRecipe(event)">
        <div class="form-grid">
          <div class="form-group" style="grid-column: 1 / -1;">
            <label for="recipe-name">Nombre de la Receta</label>
            <input type="text" id="recipe-name" required placeholder="Ej: Bowl de Pollo y Arroz...">
          </div>
        </div>

        <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 8px;">
          <label>Ingredientes de la Receta</label>
          <button type="button" class="btn btn-secondary btn-sm" onclick="addRecipeRow()">+ Añadir Ingrediente</button>
        </div>

        <div class="table-container">
          <table id="recipe-items-table">
            <thead>
              <tr>
                <th>Ingrediente</th>
                <th style="width: 130px;">Cantidad</th>
                <th style="width: 120px;">Unidad</th>
                <th style="width: 50px;"></th>
              </tr>
            </thead>
            <tbody>
              <!-- Dynamic rows -->
            </tbody>
          </table>
        </div>
        <datalist id="recipe-ingredients-datalist"></datalist>

        <div style="margin-top: 14px; display: flex; gap: 8px;">
          <button type="submit" id="btn-submit-recipe" class="btn">Guardar Receta</button>
          <button type="button" id="btn-cancel-recipe" class="btn btn-secondary" style="display: none;" onclick="cancelEditRecipe()">Cancelar Edición</button>
        </div>
      </form>
      <div id="recipe-result" class="result-box"></div>

      <!-- Catálogo de Recetas Guardadas -->
      <div style="margin-top: 24px; border-top: 1px solid var(--border); padding-top: 16px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap; gap: 8px;">
          <h3 style="font-size: var(--fs-xl); color: var(--text);">📋 Recetas Guardadas</h3>
          <div style="display: flex; gap: 8px; align-items: center;">
            <input type="text" id="recipe-search-input" placeholder="Buscar receta..." style="width: 200px; padding: 6px 10px;" oninput="filterRecipes()">
            <button type="button" class="btn btn-secondary btn-sm" onclick="fetchRecipesList()">🔄 Actualizar</button>
          </div>
        </div>
        <div class="table-container">
          <table id="recipes-catalog-table">
            <thead>
              <tr>
                <th>Receta</th>
                <th>Ingredientes</th>
                <th>Kcal</th>
                <th>Macros (P/C/G)</th>
                <th>Precio</th>
                <th style="width: 80px;">Acción</th>
              </tr>
            </thead>
            <tbody id="recipes-catalog-body">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>
        <div id="recipes-catalog-empty" style="display: none; color: var(--text-muted); padding: 12px; text-align: center;">No hay recetas guardadas.</div>
      </div>
    </section>

    <!-- TAB 3: INGREDIENT MANAGER -->
    <section id="tab-ingredient" class="tab-content {'active' if active_tab == 'ingredient' else ''}">
      <div id="ing-edit-banner" style="display: none; background: #1e3a8a; color: #bfdbfe; padding: 10px 14px; border-radius: 6px; margin-bottom: 12px; align-items: center; justify-content: space-between;">
        <span>✏️ Modo edición: <strong id="ing-edit-label"></strong> (ID: <span id="ing-edit-id"></span>)</span>
        <button type="button" class="btn btn-secondary btn-sm" onclick="cancelEditIngredient()">Cancelar Edición</button>
      </div>

      <h2>🥑 Crear / Editar Ingrediente</h2>
      <form id="form-ingredient" onsubmit="submitIngredient(event)">
        <div class="form-grid">
          <div class="form-group">
            <label for="ing-name">Nombre del Ingrediente</label>
            <input type="text" id="ing-name" required placeholder="Ej: Avena, Huevo, Aceite...">
          </div>
          <div class="form-group">
            <label for="ing-unit">Unidad Base</label>
            <select id="ing-unit">
              <option value="gr">100 Gramos (gr)</option>
              <option value="ml">100 Mililitros (ml)</option>
              <option value="u">1 Unidad (u)</option>
            </select>
          </div>
          <div class="form-group">
            <label for="ing-kcal">Calorías (kcal)</label>
            <input type="number" id="ing-kcal" step="any" min="0" required placeholder="0">
          </div>
          <div class="form-group">
            <label for="ing-protein">Proteína (g)</label>
            <input type="number" id="ing-protein" step="any" min="0" required placeholder="0">
          </div>
          <div class="form-group">
            <label for="ing-carbs">Carbohidratos (g)</label>
            <input type="number" id="ing-carbs" step="any" min="0" required placeholder="0">
          </div>
          <div class="form-group">
            <label for="ing-fat">Grasas (g)</label>
            <input type="number" id="ing-fat" step="any" min="0" required placeholder="0">
          </div>
          <div class="form-group">
            <label for="ing-price">Precio (€ por unidad base)</label>
            <input type="number" id="ing-price" step="any" min="0" placeholder="0.0">
          </div>
          <div class="form-group" style="justify-content: flex-end; padding-bottom: 6px;">
            <label for="ing-is-supplement" style="display: flex; align-items: center; gap: 8px; cursor: pointer; color: var(--text); font-size: var(--fs-lg);">
              <input type="checkbox" id="ing-is-supplement" style="width: 18px; height: 18px; accent-color: var(--primary); cursor: pointer;">
              <span>💊 Es suplemento (ej: Creatina, Omega 3...)</span>
            </label>
          </div>
        </div>
        <div style="margin-top: 14px; display: flex; gap: 8px;">
          <button type="submit" id="btn-submit-ingredient" class="btn">Guardar Ingrediente</button>
          <button type="button" id="btn-cancel-ingredient" class="btn btn-secondary" style="display: none;" onclick="cancelEditIngredient()">Cancelar Edición</button>
        </div>
      </form>
      <div id="ingredient-result" class="result-box"></div>

      <!-- Catálogo de Ingredientes Guardados -->
      <div style="margin-top: 24px; border-top: 1px solid var(--border); padding-top: 16px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap; gap: 8px;">
          <h3 style="font-size: var(--fs-xl); color: var(--text);">📋 Ingredientes Guardados</h3>
          <div style="display: flex; gap: 8px; align-items: center;">
            <input type="text" id="ing-search-input" placeholder="Buscar ingrediente o suplemento..." style="width: 220px; padding: 6px 10px;" oninput="filterIngredients()">
            <button type="button" class="btn btn-secondary btn-sm" onclick="fetchIngredientsList()">🔄 Actualizar</button>
          </div>
        </div>
        <div class="table-container">
          <table id="ingredients-catalog-table">
            <thead>
              <tr>
                <th>Nombre</th>
                <th>Unidad</th>
                <th>Kcal</th>
                <th>P (g)</th>
                <th>C (g)</th>
                <th>G (g)</th>
                <th>Precio</th>
                <th>Estado</th>
                <th style="width: 80px;">Acción</th>
              </tr>
            </thead>
            <tbody id="ingredients-catalog-body">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>
        <div id="ingredients-catalog-empty" style="display: none; color: var(--text-muted); padding: 12px; text-align: center;">No hay ingredientes guardados.</div>
      </div>

      <!-- Sección aparte: Agua y Suplementos -->
      <div style="margin-top: 24px; border-top: 1px solid var(--border); padding-top: 16px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap; gap: 8px;">
          <h3 style="font-size: var(--fs-xl); color: var(--cyan);">💧💊 Agua y Suplementos</h3>
          <span class="badge badge-info">Agua diaria: 3L (1.25 €) • Creatina diaria: 1 u (0.30 €)</span>
        </div>
        <div class="table-container">
          <table id="supplements-catalog-table">
            <thead>
              <tr>
                <th>Nombre</th>
                <th>Unidad / Consumo</th>
                <th>Kcal</th>
                <th>P (g)</th>
                <th>C (g)</th>
                <th>G (g)</th>
                <th>Precio</th>
                <th>Tipo</th>
                <th style="width: 80px;">Acción</th>
              </tr>
            </thead>
            <tbody id="supplements-catalog-body">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 4: WORKOUT LOGGER -->
    <section id="tab-workout" class="tab-content {'active' if active_tab == 'workout' else ''}">
      <h2>🏋️ Registrar Entrenamiento</h2>
      <form id="form-workout" onsubmit="submitWorkout(event)">
        <div class="form-grid">
          <div class="form-group">
            <label for="workout-date">Fecha y Hora (opcional)</label>
            <input type="datetime-local" id="workout-date" onclick="this.showPicker && this.showPicker()" onchange="loadWorkoutForSelectedDate()">
          </div>
          <div class="form-group" style="grid-column: 1 / -1;">
            <label for="workout-notes">Notas de la sesión</label>
            <input type="text" id="workout-notes" placeholder="Ej: Push day enfocado en fuerza..." onchange="scheduleWorkoutAutoSave({{ immediate: true }})">
          </div>
        </div>

        <div style="margin-top: 12px; display: flex; flex-direction: column; gap: 12px;" id="workout-exercises-container">
          <!-- Exercise blocks added dynamically -->
        </div>

        <div style="margin-top: 8px; display: flex; gap: 8px; flex-wrap: wrap;">
          <button type="button" class="btn btn-secondary btn-sm" onclick="addExerciseBlock('', 'weight_reps')">+ Añadir Ejercicio</button>
          <button type="button" class="btn btn-secondary btn-sm" style="border-color: var(--cyan); color: var(--cyan);" onclick="addExerciseBlock('', 'time')">⏱️ + Añadir Cardio (Tiempo)</button>
        </div>

        <div style="margin-top: 14px; display: flex; align-items: center; gap: 12px; flex-wrap: wrap;">
          <button type="submit" class="btn">Registrar Sesión</button>
          <span id="workout-autosave-status" aria-live="polite" style="font-size: var(--fs-md); color: var(--text-muted);"></span>
        </div>
      </form>
      <div id="workout-result" class="result-box"></div>
    </section>

    <!-- TAB 5: EXERCISES & PRS -->
    <section id="tab-exercise" class="tab-content {'active' if active_tab == 'exercise' else ''}">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; flex-wrap: wrap; gap: 8px;">
        <h2>💪 Ejercicios y Récords Personales</h2>
        <div style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
          <input type="text" id="exercise-search-input" placeholder="Buscar ejercicio..." style="width: 180px; padding: 6px 10px;" oninput="filterExercises()">
          <select id="exercise-group-filter" style="width: 160px; padding: 6px 10px;" onchange="filterExercises()">
            <option value="">Todos los grupos</option>
            <!-- Group options are built dynamically from the catalog in JS -->
          </select>
          <button type="button" class="btn btn-secondary btn-sm" onclick="fetchExercisesList()">🔄 Actualizar</button>
          <button type="button" class="btn btn-primary btn-sm" onclick="toggleNewExerciseForm()">+ Nuevo Ejercicio</button>
        </div>
      </div>

      <!-- Formulario para Añadir Ejercicio -->
      <div id="exercise-create-container" style="display: none; margin-bottom: 20px; background: rgba(15, 23, 42, 0.6); padding: 16px; border: 1px solid var(--border); border-radius: var(--radius);">
        <h3 style="font-size: var(--fs-base); margin-bottom: 12px; color: var(--text);">➕ Añadir Nuevo Ejercicio</h3>
        <form id="form-create-exercise" onsubmit="submitNewExercise(event)">
          <div class="form-grid">
            <div class="form-group">
              <label for="new-exercise-name">Nombre del Ejercicio</label>
              <input type="text" id="new-exercise-name" required placeholder="Ej: Press banca con mancuernas">
            </div>
            <div class="form-group">
              <label for="new-exercise-muscle">Grupo Muscular</label>
              <input type="text" id="new-exercise-muscle" placeholder="Ej: pecho, hombro, pierna..." list="exercise-muscle-datalist">
              <datalist id="exercise-muscle-datalist">
                <!-- Filled dynamically from catalog groups in JS -->
              </datalist>
            </div>
            <div class="form-group">
              <label for="new-exercise-type">Tipo de Ejercicio</label>
              <select id="new-exercise-type">
                <option value="weight_reps" selected>Peso y Repeticiones (Fuerza)</option>
                <option value="time">Tiempo (Duración)</option>
                <option value="distance">Distancia</option>
              </select>
            </div>
          </div>
          <div style="margin-top: 12px; display: flex; gap: 8px;">
            <button type="submit" class="btn btn-primary btn-sm">Guardar Ejercicio</button>
            <button type="button" class="btn btn-secondary btn-sm" onclick="toggleNewExerciseForm(false)">Cancelar</button>
          </div>
        </form>
        <div id="exercise-create-result" class="result-box" style="margin-top: 10px;"></div>
      </div>

      <!-- Tabla de Ejercicios y Récords -->
      <div class="table-container">
        <table id="exercises-catalog-table">
          <thead>
            <tr>
              <th>Ejercicio</th>
              <th>Grupo</th>
              <th>Tipo</th>
              <th>1RM Estimado</th>
              <th>Peso 1RM</th>
              <th>Peso Máx</th>
              <th>Editar</th>
            </tr>
          </thead>
          <tbody id="exercises-catalog-body">
            <!-- Populated via JS -->
          </tbody>
        </table>
      </div>
      <div id="exercises-catalog-empty" style="display: none; color: var(--text-muted); padding: 16px; text-align: center;">No hay ejercicios registrados.</div>
    </section>

    <!-- TAB 6: BODY PROGRESS TRACKING -->
    <section id="tab-progress" class="tab-content {'active' if active_tab == 'progress' else ''}">
      <h2>📈 Progreso Corporal</h2>
      <form id="form-body-progress" onsubmit="submitBodyProgress(event)">
        <div class="form-grid">
          <div class="form-group">
            <label for="progress-date">Fecha</label>
            <input type="date" id="progress-date" required onclick="this.showPicker && this.showPicker()">
          </div>
          <div class="form-group">
            <label for="progress-weight">Peso (kg)</label>
            <input type="number" id="progress-weight" step="any" min="0.1" placeholder="Ej: 76.5">
          </div>
          <div class="form-group">
            <label for="progress-waist">Cintura (cm)</label>
            <input type="number" id="progress-waist" step="any" min="0.1" placeholder="Ej: 81.0">
          </div>
          <div class="form-group">
            <label for="progress-chest">Pecho (cm)</label>
            <input type="number" id="progress-chest" step="any" min="0.1" placeholder="Ej: 102.0">
          </div>
          <div class="form-group">
            <label for="progress-arm">Brazo (cm)</label>
            <input type="number" id="progress-arm" step="any" min="0.1" placeholder="Ej: 36.5">
          </div>
          <div class="form-group">
            <label for="progress-leg">Pierna (cm)</label>
            <input type="number" id="progress-leg" step="any" min="0.1" placeholder="Ej: 58.0">
          </div>
          <div class="form-group" style="grid-column: 1 / -1;">
            <label for="progress-notes">Notas (opcional)</label>
            <input type="text" id="progress-notes" placeholder="Ej: Medición en ayunas...">
          </div>
        </div>
        <div style="margin-top: 14px; display: flex; gap: 8px; flex-wrap: wrap;">
          <button type="submit" id="btn-submit-progress" class="btn">Guardar Progreso</button>
          <button type="button" class="btn btn-secondary" onclick="resetBodyProgressForm()">Limpiar</button>
        </div>
      </form>
      <div id="progress-result" class="result-box"></div>

      <!-- Monthly Chart & Day Measurements -->
      <div style="margin-top: 16px; border-top: 1px solid var(--border); padding-top: 16px; display: flex; flex-direction: column; gap: 12px;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
          <h3 style="font-size: var(--fs-xl); color: var(--text);">📅 Evolución Mensual</h3>
          <div style="display: flex; align-items: center; gap: 6px; flex-wrap: wrap;">
            <button type="button" class="btn btn-secondary btn-sm" onclick="shiftProgressMonth(-1)" title="Mes anterior">◀</button>
            <input type="month" id="progress-month" style="padding: 6px 10px; width: 170px;" onchange="fetchBodyProgress()" onclick="this.showPicker && this.showPicker()">
            <button type="button" class="btn btn-secondary btn-sm" onclick="shiftProgressMonth(1)" title="Mes siguiente">▶</button>
            <button type="button" class="btn btn-secondary btn-sm" onclick="fetchBodyProgress()">🔄</button>
          </div>
        </div>

        <div class="progress-metric-pills" id="progress-metric-pills">
          <button type="button" class="progress-pill active" data-metric="weight_kg" onclick="setProgressMetric('weight_kg')">⚖️ Peso (kg)</button>
          <button type="button" class="progress-pill" data-metric="waist_cm" onclick="setProgressMetric('waist_cm')">📏 Cintura (cm)</button>
          <button type="button" class="progress-pill" data-metric="chest_cm" onclick="setProgressMetric('chest_cm')">💪 Pecho (cm)</button>
          <button type="button" class="progress-pill" data-metric="arm_cm" onclick="setProgressMetric('arm_cm')">💪 Brazo (cm)</button>
          <button type="button" class="progress-pill" data-metric="leg_cm" onclick="setProgressMetric('leg_cm')">🦵 Pierna (cm)</button>
        </div>

        <div id="progress-chart-container" class="progress-chart-wrap">
          <div id="progress-chart-svg-wrap"></div>
          <div id="progress-chart-empty" style="display: none; color: var(--text-muted); padding: 24px 12px; text-align: center;">
            No hay mediciones registradas en este mes. Registra tu primer progreso arriba.
          </div>
          <div id="progress-chart-hint" style="display: none; color: var(--text-muted); font-size: var(--fs-xs); text-align: center; margin-top: 8px;">
            Haz clic en cualquier punto de la gráfica para ver todas las mediciones de ese día.
          </div>
        </div>

        <div id="progress-day-detail" style="display: none; background: var(--input-bg); border: 1px solid var(--border); border-radius: var(--radius); padding: 14px; flex-direction: column; gap: 10px;"></div>
      </div>
    </section>

    <!-- TAB 7: DAILY SUMMARY -->
    <section id="tab-summary" class="tab-content {'active' if active_tab == 'summary' else ''}">
      <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 16px;">
        <h2>📊 Resumen Diario</h2>
        <div style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
          <input type="date" id="summary-date" style="padding: 6px 10px; width: 160px;" onchange="fetchSummary()" onclick="this.showPicker && this.showPicker()">
          <button type="button" class="btn btn-secondary btn-sm" onclick="fetchSummary()">🔄 Actualizar</button>
          <button type="button" class="btn btn-primary btn-sm" id="btn-sync-health" onclick="syncGoogleHealthUI()">☁️ Sincronizar Google Health</button>
        </div>
      </div>

      <div id="summary-cards" style="display: flex; flex-direction: column; gap: 20px;">
        <!-- 1. Macro Goals, Consumed & Remaining -->
        <div>
          <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 8px;">
            <h3 style="font-size: var(--fs-base); color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.5px;">🎯 Objetivos <span id="goal-active-label" style="font-size: var(--fs-xs); color: var(--primary); text-transform: none;"></span></h3>
            <div style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap;">
              <button type="button" class="btn btn-secondary btn-sm" id="btn-toggle-day-off" onclick="toggleDayOffUI()" title="Alternar entre objetivos de Día de Entreno y Day Off">🏋️ Día Entreno</button>
              <button type="button" class="btn btn-secondary btn-sm" id="btn-config-goals" onclick="toggleGoalProfilesPanel()">⚙️ Objetivos</button>
            </div>
          </div>
          <div id="goal-profiles-panel" style="display: none; background: rgba(15, 23, 42, 0.7); border: 1px solid var(--border); border-radius: 8px; padding: 14px; margin-bottom: 12px;">
            <div style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap; margin-bottom: 14px;">
              <span style="font-size: var(--fs-sm); color: var(--text-muted);">Perfil:</span>
              <div id="goal-profile-tabs" style="display: flex; gap: 6px;">
                <button type="button" class="btn btn-secondary btn-sm" id="goal-tab-bulk" onclick="selectGoalProfile('bulk')" title="Perfil Bulk">💪 Bulk</button>
                <button type="button" class="btn btn-secondary btn-sm" id="goal-tab-cut" onclick="selectGoalProfile('cut')" title="Perfil Cut">🔥 Cut</button>
                <button type="button" class="btn btn-secondary btn-sm" id="goal-tab-maintain" onclick="selectGoalProfile('maintain')" title="Perfil Maintain">⚖️ Maintain</button>
              </div>
              <span id="goal-active-badge" style="font-size: var(--fs-sm); color: var(--text-muted);"></span>
              <button type="button" class="btn btn-primary btn-sm" id="btn-activate-profile" onclick="activateGoalProfile()" style="display: none;">Usar este perfil</button>
            </div>
            <div style="display: flex; flex-direction: column; gap: 20px;">
              <form id="form-goal-training" onsubmit="saveGoalProfile(event, false)" style="display: flex; flex-direction: column; gap: 8px;">
                <div style="font-weight: 700; font-size: var(--fs-md); color: var(--primary);">🏋️ Día de Entreno <span id="goal-form-profile-name" style="color: var(--text-muted); font-weight: 600;"></span></div>
                <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;">
                  <div><label style="font-size: var(--fs-xs);">Kcal</label><input type="number" id="goal-tr-kcal" step="any" min="0" required placeholder="2500"></div>
                  <div><label style="font-size: var(--fs-xs);">Proteína (g)</label><input type="number" id="goal-tr-protein" step="any" min="0" required placeholder="180"></div>
                  <div><label style="font-size: var(--fs-xs);">Carbs (g)</label><input type="number" id="goal-tr-carbs" step="any" min="0" required placeholder="280"></div>
                  <div><label style="font-size: var(--fs-xs);">Grasas (g)</label><input type="number" id="goal-tr-fat" step="any" min="0" required placeholder="70"></div>
                </div>
                <button type="submit" class="btn btn-primary btn-sm" style="align-self: flex-start;">Guardar Perfil</button>
              </form>
              <form id="form-goal-dayoff" onsubmit="saveGoalProfile(event, true)" style="display: flex; flex-direction: column; gap: 8px; border-top: 1px solid var(--border); padding-top: 14px;">
                <div style="font-weight: 700; font-size: var(--fs-md); color: var(--warning);">🏖️ Day Off <span id="goal-form-profile-name-off" style="color: var(--text-muted); font-weight: 600;"></span></div>
                <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px;">
                  <div><label style="font-size: var(--fs-xs);">Kcal</label><input type="number" id="goal-off-kcal" step="any" min="0" required placeholder="2100"></div>
                  <div><label style="font-size: var(--fs-xs);">Proteína (g)</label><input type="number" id="goal-off-protein" step="any" min="0" required placeholder="180"></div>
                  <div><label style="font-size: var(--fs-xs);">Carbs (g)</label><input type="number" id="goal-off-carbs" step="any" min="0" required placeholder="180"></div>
                  <div><label style="font-size: var(--fs-xs);">Grasas (g)</label><input type="number" id="goal-off-fat" step="any" min="0" required placeholder="70"></div>
                </div>
                <button type="submit" class="btn btn-secondary btn-sm" style="align-self: flex-start; border-color: var(--warning); color: #fcd34d;">Guardar Day Off</button>
              </form>
            </div>
          </div>
          <div class="macro-preview" id="summary-macros" style="grid-template-columns: repeat(2, 1fr);"></div>
        </div>

        <!-- 2. Health & Activity Metrics (Steps, Sleep, Weight) -->
        <div>
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <h3 style="font-size: var(--fs-base); color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.5px;">👟 Actividad y Salud</h3>
            <span style="font-size: var(--fs-sm); color: var(--text-muted);">Métricas del día</span>
          </div>
          <div class="macro-preview" id="summary-health" style="grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));"></div>
        </div>

        <!-- 3. Day's Meals -->
        <div>
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <h3 style="font-size: var(--fs-base); color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.5px;">🥗 Comidas del Día</h3>
            <span id="summary-spend-badge" class="badge badge-info" style="font-size: var(--fs-md);">Gasto: 0.00 €</span>
          </div>
          <div id="summary-meals-container" style="display: flex; flex-direction: column; gap: 12px;"></div>
          <table style="display: none;"><tbody id="summary-meals-body"></tbody></table>
          <div id="summary-meals-empty" style="display: none; color: var(--text-muted); padding: 12px; text-align: center;">No hay comidas registradas para este día.</div>
        </div>

        <!-- 3b. Water & Supplements -->
        <div>
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <h3 style="font-size: var(--fs-base); color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.5px;">💧💊 Agua y Suplementos</h3>
            <span id="summary-water-supplements-badge" class="badge badge-info" style="font-size: var(--fs-md);">Subtotal: 1.25 €</span>
          </div>
          <div id="summary-water-supplements-container" style="display: flex; flex-direction: column; gap: 12px;"></div>
        </div>

        <!-- 4. Day's Workouts -->
        <div>
          <h3 style="font-size: var(--fs-base); color: var(--text-muted); margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.5px;">🏋️ Entrenamientos Realizados</h3>
          <div id="summary-workouts-container" style="display: flex; flex-direction: column; gap: 10px;"></div>
          <div id="summary-workouts-empty" style="display: none; color: var(--text-muted); padding: 12px; text-align: center;">No hay entrenamientos registrados para este día.</div>
        </div>
      </div>

      <div id="summary-result" class="result-box"></div>
    </section>
  </div>

  <script>
    // Tab switching
    function switchTab(tabName) {{
      document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
      document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
      const activeBtn = document.querySelector(`.tab-btn[data-tab="${{tabName}}"]`) || Array.from(document.querySelectorAll('.tab-btn')).find(b => b.textContent.toLowerCase().includes(tabName));
      if (activeBtn) activeBtn.classList.add('active');
      const target = document.getElementById('tab-' + tabName);
      if (target) target.classList.add('active');
      if (tabName === 'ingredient') fetchIngredientsList();
      if (tabName === 'recipe') fetchRecipesList();
      if (tabName === 'workout') fetchExercisesList();
      if (tabName === 'workout') loadWorkoutForSelectedDate();
      if (tabName === 'exercise') fetchExercisesList();
      if (tabName === 'progress') fetchBodyProgress();
      if (tabName === 'summary') fetchSummary();
    }}

    // Date helpers (ISO for inputs, DD-MM-YYYY for backend)
    function formatTodayIso(withTime = false) {{
      const d = new Date();
      const pad = n => String(n).padStart(2, '0');
      const datePart = `${{d.getFullYear()}}-${{pad(d.getMonth() + 1)}}-${{pad(d.getDate())}}`;
      if (withTime) {{
        return `${{datePart}}T${{pad(d.getHours())}}:${{pad(d.getMinutes())}}`;
      }}
      return datePart;
    }}

    function toBackendDate(val) {{
      if (!val) return '';
      if (/^\\d{{2}}-\\d{{2}}-\\d{{4}}/.test(val)) return val;
      if (/^\\d{{4}}-\\d{{2}}-\\d{{2}}/.test(val)) {{
        const parts = val.split('-');
        return `${{parts[2]}}-${{parts[1]}}-${{parts[0]}}`;
      }}
      return val;
    }}

    function toBackendDateTime(val) {{
      if (!val) return undefined;
      if (val.includes('T')) {{
        const [d, t] = val.split('T');
        return `${{toBackendDate(d)}} ${{t}}`;
      }}
      return toBackendDate(val);
    }}

    document.getElementById('meal-date').value = formatTodayIso(false);
    document.getElementById('workout-date').value = formatTodayIso(true);
    document.getElementById('progress-date').value = formatTodayIso(false);
    document.getElementById('progress-month').value = formatTodayIso(false).slice(0, 7);
    document.getElementById('summary-date').value = formatTodayIso(false);

    // Dynamic Recipe Rows
    function addRecipeRow(name = '', qty = 100, unit = 'gr') {{
      const tbody = document.querySelector('#recipe-items-table tbody');
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td><input type="text" class="rec-item-name" list="recipe-ingredients-datalist" autocomplete="off" required value="${{name}}" placeholder="Buscar ingrediente..." oninput="onRecipeItemInput(this)"></td>
        <td><input type="number" class="rec-item-qty" required value="${{qty}}" min="0.1" step="any"></td>
        <td>
          <select class="rec-item-unit">
            <option value="gr" ${{unit === 'gr' ? 'selected' : ''}}>gr</option>
            <option value="ml" ${{unit === 'ml' ? 'selected' : ''}}>ml</option>
            <option value="u" ${{unit === 'u' ? 'selected' : ''}}>u</option>
          </select>
        </td>
        <td><button type="button" class="btn btn-danger btn-sm" onclick="this.closest('tr').remove()">×</button></td>
      `;
      tbody.appendChild(tr);
      const recInput = tr.querySelector('.rec-item-name');
      if (recInput) {{
        attachAutocomplete(
          recInput,
          () => allIngredients.map(i => ({{ value: i.name, sub: `${{i.unit}} | ${{i.kcal || 0}} kcal` }})),
          () => onRecipeItemInput(recInput)
        );
      }}
    }}
    // Start with 1 clean empty row instead of hardcoded chicken and rice
    addRecipeRow('', 100, 'gr');

    // Dynamic Workout Exercises & Sets
    let exerciseCount = 0;
    function getSetsTableHeaderHtml(mode) {{
      if (mode === 'time') {{
        return '<tr><th style="width: 50px;">Set</th><th>Duración (minutos)</th><th style="width: 40px;"></th></tr>';
      }}
      return '<tr><th style="width: 50px;">Set</th><th>Peso (kg)</th><th>Reps</th><th>1RM Est.</th><th style="width: 40px;"></th></tr>';
    }}

    function addExerciseBlock(name = '', mode = 'weight_reps') {{
      exerciseCount++;
      const id = 'ex-' + exerciseCount;
      const container = document.getElementById('workout-exercises-container');
      const div = document.createElement('div');
      div.id = id;
      div.style.cssText = 'background: var(--input-bg); border: 1px solid var(--border); border-radius: 6px; padding: 12px; display: flex; flex-direction: column; gap: 8px;';
      const placeholderText = mode === 'time' ? 'Nombre del cardio (ej: Cinta, Bici, Elíptica...)' : 'Nombre del ejercicio...';
      div.innerHTML = `
        <div style="display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap;">
          <input type="text" class="ex-name" list="exercises-datalist" autocomplete="off" required value="${{name}}" style="font-weight: 700; flex: 1 1 200px;" placeholder="${{placeholderText}}" oninput="onExerciseNameInput('${{id}}', this)" onchange="scheduleWorkoutAutoSave({{ immediate: true }})">
          <select class="ex-mode" style="padding: 6px 10px; font-size: var(--fs-md);" onchange="onExerciseModeChange('${{id}}', this.value)">
            <option value="weight_reps" ${{mode === 'weight_reps' ? 'selected' : ''}}>🏋️ Peso y Reps</option>
            <option value="time" ${{mode === 'time' ? 'selected' : ''}}>⏱️ Cardio / Tiempo (min)</option>
          </select>
          <button type="button" class="btn btn-danger btn-sm" onclick="removeExerciseBlock('${{id}}')">Eliminar Ejercicio</button>
        </div>
        <div class="ex-max-weight-ref" style="display: none; align-items: center; gap: 8px; flex-wrap: wrap; font-size: var(--fs-md); color: var(--text-muted); padding: 2px 2px;"></div>
        <div class="table-container">
          <table class="sets-table">
            <thead>${{getSetsTableHeaderHtml(mode)}}</thead>
            <tbody></tbody>
          </table>
        </div>
        <button type="button" class="btn btn-secondary btn-sm btn-add-set" style="align-self: flex-start;" onclick="addSetRow('${{id}}')">${{mode === 'time' ? '+ Añadir Intervalo / Serie' : '+ Añadir Serie'}}</button>
      `;
      container.appendChild(div);
      const exInput = div.querySelector('.ex-name');
      if (exInput) {{
        attachAutocomplete(
          exInput,
          () => allExercises.map(ex => {{
            if (ex.type === 'time') return {{ value: ex.name, sub: '⏱️ Tiempo' }};
            const parts = [];
            if (ex.muscle_group && ex.muscle_group !== 'unknown') parts.push(ex.muscle_group);
            if (ex.pr && ex.pr.max_weight !== undefined && ex.pr.max_weight !== null) {{
              parts.push(`Máx ${{ex.pr.max_weight}} kg`);
            }}
            return {{ value: ex.name, sub: parts.join(' · ') }};
          }}),
          () => {{
            onExerciseNameInput(id, exInput);
            scheduleWorkoutAutoSave({{ immediate: true }});
          }}
        );
      }}
      addSetRow(id, 1, '', '', '');
      if (name) updateExerciseMaxWeightRef(id);
      return div;
    }}

    function removeExerciseBlock(exBlockId) {{
      const block = document.getElementById(exBlockId);
      if (block) block.remove();
      scheduleWorkoutAutoSave({{ immediate: true }});
    }}

    function updateExerciseMaxWeightRef(exBlockId, matchedEx = null) {{
      const block = document.getElementById(exBlockId);
      if (!block) return;
      const refEl = block.querySelector('.ex-max-weight-ref');
      if (!refEl) return;
      const mode = block.querySelector('.ex-mode')?.value || 'weight_reps';
      if (mode === 'time') {{
        refEl.style.display = 'none';
        refEl.innerHTML = '';
        return;
      }}
      let matched = matchedEx;
      if (!matched) {{
        const val = normalizeText(block.querySelector('.ex-name')?.value || '');
        matched = val ? allExercises.find(ex => normalizeText(ex.name) === val) : null;
      }}
      if (!matched || !matched.pr || matched.pr.max_weight === undefined || matched.pr.max_weight === null) {{
        refEl.style.display = 'none';
        refEl.innerHTML = '';
        return;
      }}
      const pr = matched.pr;
      const repsStr = pr.max_weight_reps ? ` × ${{pr.max_weight_reps}}` : '';
      const setsSuffix = pr.max_weight_sets && pr.max_weight_sets > 1 ? ` (${{pr.max_weight_sets}})` : '';
      const dateHtml = pr.max_weight_date
        ? `<span style="font-size: var(--fs-xs); color: var(--text-muted); white-space: nowrap;">(${{escapeHtml(pr.max_weight_date)}})</span>`
        : '';
      refEl.innerHTML = `
        <span>Peso Máx:</span>
        <span class="badge badge-warning">💪 ${{pr.max_weight}} kg${{repsStr}}${{setsSuffix}}</span>
        ${{dateHtml}}
      `;
      refEl.style.display = 'flex';
    }}

    function refreshAllWorkoutExerciseRefs() {{
      document.querySelectorAll('#workout-exercises-container > div').forEach(block => {{
        if (block.id) updateExerciseMaxWeightRef(block.id);
      }});
    }}

    function onExerciseNameInput(exBlockId, inputEl) {{
      const val = normalizeText(inputEl ? inputEl.value : '');
      if (!val) {{
        updateExerciseMaxWeightRef(exBlockId, null);
        return;
      }}
      const matched = allExercises.find(ex => normalizeText(ex.name) === val);
      if (matched && (matched.type === 'time' || matched.type === 'weight_reps')) {{
        const block = document.getElementById(exBlockId);
        const modeSelect = block ? block.querySelector('.ex-mode') : null;
        if (modeSelect && modeSelect.value !== matched.type) {{
          modeSelect.value = matched.type;
          onExerciseModeChange(exBlockId, matched.type);
        }}
      }}
      updateExerciseMaxWeightRef(exBlockId, matched || null);
    }}

    function onExerciseModeChange(exBlockId, mode) {{
      const block = document.getElementById(exBlockId);
      if (!block) return;
      const thead = block.querySelector('.sets-table thead');
      const tbody = block.querySelector('.sets-table tbody');
      const exInput = block.querySelector('.ex-name');
      const addBtn = block.querySelector('.btn-add-set');
      if (thead) thead.innerHTML = getSetsTableHeaderHtml(mode);
      if (exInput) {{
        exInput.placeholder = mode === 'time' ? 'Nombre del cardio (ej: Cinta, Bici, Elíptica...)' : 'Nombre del ejercicio...';
      }}
      if (addBtn) {{
        addBtn.textContent = mode === 'time' ? '+ Añadir Intervalo / Serie' : '+ Añadir Serie';
      }}
      if (tbody) {{
        tbody.innerHTML = '';
        addSetRow(exBlockId, 1, '', '', '');
      }}
      updateExerciseMaxWeightRef(exBlockId);
    }}

    function addSetRow(exBlockId, setNum, reps = '', weight = '', durationMin = '') {{
      const block = document.getElementById(exBlockId);
      const mode = block?.querySelector('.ex-mode')?.value || 'weight_reps';
      const tbody = document.querySelector(`#${{exBlockId}} .sets-table tbody`);
      const rowCount = tbody.children.length + 1;
      const num = setNum || rowCount;
      const tr = document.createElement('tr');

      if (mode === 'time') {{
        tr.innerHTML = `
          <td><span class="badge badge-info set-num">${{num}}</span></td>
          <td><input type="number" class="set-duration-min" required value="${{durationMin}}" placeholder="Minutos (ej: 20)" step="any" min="0.1" style="width: 150px;" oninput="onWorkoutSetInput(this)" onchange="scheduleWorkoutAutoSave({{ immediate: true }})"></td>
          <td><button type="button" class="btn btn-danger btn-sm" onclick="removeSetRow(this, '${{exBlockId}}')">×</button></td>
        `;
        tbody.appendChild(tr);
        return tr;
      }}

      const calc1rm = (w, r) => r === 1 ? w : Math.round(w * (1 + r / 30) * 100) / 100;
      const hasValues = reps !== '' && weight !== '';
      const initial1rm = hasValues ? `${{calc1rm(Number(weight), Number(reps))}} kg` : '-';

      tr.innerHTML = `
        <td><span class="badge badge-info set-num">${{num}}</span></td>
        <td><input type="number" class="set-weight" required value="${{weight}}" placeholder="kg" step="any" min="0" style="width: 90px;" oninput="updateSet1RM(this)" onchange="scheduleWorkoutAutoSave({{ immediate: true }})"></td>
        <td><input type="number" class="set-reps" required value="${{reps}}" placeholder="Reps" min="1" style="width: 80px;" oninput="updateSet1RM(this)" onchange="scheduleWorkoutAutoSave({{ immediate: true }})"></td>
        <td><span class="set-1rm" style="color: var(--primary); font-weight: 700;">${{initial1rm}}</span></td>
        <td><button type="button" class="btn btn-danger btn-sm" onclick="removeSetRow(this, '${{exBlockId}}')">×</button></td>
      `;
      tbody.appendChild(tr);
      return tr;
    }}

    function updateSet1RM(input) {{
      const tr = input.closest('tr');
      const repsRaw = tr.querySelector('.set-reps').value;
      const weightRaw = tr.querySelector('.set-weight').value;
      if (repsRaw === '' || weightRaw === '') {{
        tr.querySelector('.set-1rm').textContent = '-';
        return;
      }}
      const reps = parseFloat(repsRaw) || 0;
      const weight = parseFloat(weightRaw) || 0;
      const est1rm = reps === 1 ? weight : Math.round(weight * (1 + reps / 30) * 100) / 100;
      tr.querySelector('.set-1rm').textContent = `${{est1rm}} kg`;
      onWorkoutSetInput(input);
    }}

    function onWorkoutSetInput(input) {{
      const tr = input ? input.closest('tr') : null;
      if (!tr) return;
      const durInput = tr.querySelector('.set-duration-min');
      if (durInput) {{
        const mins = Number(String(durInput.value).trim());
        if (String(durInput.value).trim() !== '' && Number.isFinite(mins) && mins > 0) {{
          scheduleWorkoutAutoSave({{ immediate: false }});
        }}
        return;
      }}
      const weightRaw = String(tr.querySelector('.set-weight')?.value ?? '').trim();
      const repsRaw = String(tr.querySelector('.set-reps')?.value ?? '').trim();
      if (weightRaw === '' || repsRaw === '') return;
      const weight = Number(weightRaw);
      const reps = Number(repsRaw);
      if (Number.isFinite(weight) && weight >= 0 && Number.isInteger(reps) && reps >= 1) {{
        scheduleWorkoutAutoSave({{ immediate: false }});
      }}
    }}

    function removeSetRow(btn, exBlockId) {{
      const tr = btn ? btn.closest('tr') : null;
      if (tr) tr.remove();
      renumberSets(exBlockId);
      scheduleWorkoutAutoSave({{ immediate: true }});
    }}

    function renumberSets(exBlockId) {{
      const tbody = document.querySelector(`#${{exBlockId}} .sets-table tbody`);
      Array.from(tbody.children).forEach((tr, idx) => {{
        tr.querySelector('.set-num').textContent = idx + 1;
      }});
    }}

    function handleWorkoutFormKeydown(e) {{
      if (e.key !== 'Enter' && e.keyCode !== 13) return;
      const target = e.target;
      if (!target) return;
      const tag = target.tagName;
      if (tag === 'BUTTON' || tag === 'TEXTAREA') return;

      if (target.closest && target.closest('.sets-table tbody tr')) {{
        e.preventDefault();
        scheduleWorkoutAutoSave({{ immediate: true }});
        const block = target.closest('#workout-exercises-container > div');
        if (block && block.id) {{
          const newRow = addSetRow(block.id);
          const nextInput = newRow
            ? newRow.querySelector('.set-weight, .set-duration-min')
            : null;
          if (nextInput) nextInput.focus();
        }}
        return;
      }}

      if (tag === 'INPUT' || tag === 'SELECT') {{
        e.preventDefault();
      }}
    }}

    const workoutFormEl = document.getElementById('form-workout');
    if (workoutFormEl) {{
      workoutFormEl.addEventListener('keydown', handleWorkoutFormKeydown);
    }}

    addExerciseBlock();

    // Universal Dispatch & Result Display
    function summarizeSuccess(data, payload) {{
      const d = data || {{}};
      if (d.exercise && d.exercise.name) return `Ejercicio «${{d.exercise.name}}» guardado`;
      if (d.ingredient && d.ingredient.name) return `Ingrediente «${{d.ingredient.name}}» guardado`;
      if (d.recipe && d.recipe.name) return `Receta «${{d.recipe.name}}» guardada`;
      if (d.goal) return `Objetivo actualizado`;
      if (d.entry_id) return `Comida registrada`;
      if (d.session) return d.overwritten ? `Entrenamiento sobrescrito` : `Entrenamiento registrado`;
      if (d.progress && d.progress.date) return `Progreso del ${{d.progress.date}} guardado`;
      return 'Operación completada con éxito';
    }}

    async function executeAction(toolName, payload, resultElementId, promptDescription) {{
      const resEl = document.getElementById(resultElementId);
      resEl.style.display = 'flex';
      resEl.style.background = '#022c22';
      resEl.style.color = '#a7f3d0';
      resEl.innerHTML = `⏳ Enviando a Fitness AI...`;

      try {{
        const resp = await fetch(`/api/${{toolName}}`, {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify(payload)
        }});
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();

        if (data.status === 'ok') {{
          resEl.innerHTML = `
            <strong>✅ ${{summarizeSuccess(data, payload)}}</strong>
            <details>
              <summary>Ver respuesta completa</summary>
              <pre>${{JSON.stringify(data, null, 2)}}</pre>
            </details>
          `;
          return data;
        }} else {{
          throw new Error(data.message || data.code || 'Error desconocido');
        }}
      }} catch (err) {{
        // Fallback / Offline Hermes prompt copy mode
        resEl.style.background = '#3b1d04';
        resEl.style.color = '#fed7aa';
        resEl.innerHTML = `
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <strong>ℹ️ Modo Asistente / Hermes Prompt</strong>
            <span class="badge" style="background: #9a3412; color: #ffedd5;">Directo / Copiar</span>
          </div>
          <p style="font-size: var(--fs-md);">${{err.message.includes('fetch') ? 'Servidor local no detectado por CORS/Red directa. Puedes copiar el comando para Hermes:' : err.message}}</p>
          <div class="copy-area">
            <span>${{promptDescription}}</span>
            <button class="btn btn-sm" onclick="navigator.clipboard.writeText('${{promptDescription.replace(/'/g, "\\\\'")}}'); this.textContent = '¡Copiado!';">Copiar</button>
          </div>
        `;
        return null;
      }}
    }}

    // Catalogs State
    let allIngredients = [];
    let allRecipes = [];
    let editingIngredientId = null;
    let editingRecipeId = null;

    function showToast(message, type = 'info') {{
      let container = document.getElementById('toast-container');
      if (!container) {{
        container = document.createElement('div');
        container.id = 'toast-container';
        container.style.cssText = 'position: fixed; bottom: 20px; right: 20px; z-index: 9999; display: flex; flex-direction: column; gap: 10px; max-width: 380px;';
        document.body.appendChild(container);
      }}
      const toast = document.createElement('div');
      const bg = type === 'ok' ? '#065f46' : (type === 'error' ? '#991b1b' : '#1e3a8a');
      const border = type === 'ok' ? '#059669' : (type === 'error' ? '#dc2626' : '#3b82f6');
      toast.style.cssText = `background: ${{bg}}; border: 1px solid ${{border}}; color: #ffffff; padding: 12px 16px; border-radius: 6px; box-shadow: 0 4px 12px rgba(0,0,0,0.4); font-size: var(--fs-lg); transition: opacity 0.3s ease; display: flex; align-items: center; justify-content: space-between; gap: 8px;`;
      toast.innerHTML = `<span>${{escapeHtml(message)}}</span><button style="background: none; border: none; color: #fff; cursor: pointer; font-size: var(--fs-xl); line-height: 1;" onclick="this.parentElement.remove()">×</button>`;
      container.appendChild(toast);
      setTimeout(() => {{
        toast.style.opacity = '0';
        setTimeout(() => toast.remove(), 300);
      }}, 4000);
    }}

    async function syncGoogleHealthUI() {{
      const btnSummary = document.getElementById('btn-sync-health');
      const btns = [btnSummary].filter(Boolean);
      
      btns.forEach(b => {{
        b.disabled = true;
        b.dataset.origText = b.innerHTML;
        b.innerHTML = '⏳ Sincronizando...';
      }});

      const dateInput = document.getElementById('summary-date');
      let targetDate = '';
      if (dateInput && dateInput.value) {{
        const parts = dateInput.value.split('-');
        if (parts.length === 3) targetDate = `${{parts[2]}}-${{parts[1]}}-${{parts[0]}}`;
      }}

      try {{
        const res = await fetch('/api/sync_google_health', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ date: targetDate || undefined }})
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          const meals = data.meals_synced || 0;
          const steps = data.steps_fetched || 0;
          const sleep = data.sleep_sessions_fetched || 0;
          const weight = data.weight_records_fetched || 0;
          const wtVal = data.latest_weight_kg ? ` (${{data.latest_weight_kg}} kg)` : '';
          showToast(`☁️ Sincronizado con Google Health: ${{meals}} comidas, ${{steps}} pasos, ${{sleep}} sesiones de sueño, ${{weight}} pesos${{wtVal}}`, 'ok');
          await fetchSummary();
          const progressMonthInput = document.getElementById('progress-month');
          if (progressMonthInput && dateInput && dateInput.value && dateInput.value.length >= 7) {{
            progressMonthInput.value = dateInput.value.slice(0, 7);
          }}
          await fetchBodyProgress(targetDate || null);
        }} else {{
          showToast(data.message || 'Error al sincronizar con Google Health', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión con Google Health: ${{err.message}}`, 'error');
      }} finally {{
        btns.forEach(b => {{
          b.disabled = false;
          b.innerHTML = b.dataset.origText || '☁️ Sincronizar Google Health';
        }});
      }}
    }}

    function escapeHtml(text) {{
      if (text === null || text === undefined) return '';
      return String(text)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }}

    function onMealItemTypeChange() {{
      updateMealDatalist();
      const type = document.getElementById('meal-item-type')?.value;
      const unitEl = document.getElementById('meal-unit');
      const qtyEl = document.getElementById('meal-qty');
      if (type === 'recipe') {{
        if (unitEl) unitEl.value = 'u';
        if (qtyEl) qtyEl.placeholder = '1';
      }} else {{
        if (qtyEl) qtyEl.placeholder = '100';
        const val = normalizeText(document.getElementById('meal-item')?.value);
        const matched = allIngredients.find(i => normalizeText(i.name) === val);
        if (unitEl) unitEl.value = (matched && matched.unit) ? matched.unit : 'gr';
      }}
    }}

    function updateMealDatalist() {{
      const type = document.getElementById('meal-item-type').value;
      const datalist = document.getElementById('meal-items-datalist');
      if (!datalist) return;
      datalist.innerHTML = '';
      if (type === 'ingredient') {{
        allIngredients.forEach(i => {{
          const opt = document.createElement('option');
          opt.value = i.name;
          opt.label = `${{i.unit}} | ${{i.kcal || 0}} kcal`;
          datalist.appendChild(opt);
        }});
      }} else {{
        allRecipes.forEach(r => {{
          const opt = document.createElement('option');
          opt.value = r.name;
          opt.label = `${{r.kcal || 0}} kcal`;
          datalist.appendChild(opt);
        }});
      }}
    }}

    function normalizeText(str) {{
      return String(str || '')
        .normalize('NFKD')
        .replace(/[\\u0300-\\u036f]/g, '')
        .toLowerCase()
        .trim();
    }}

    function attachAutocomplete(input, getOptions, onPick) {{
      if (!input || input.dataset.acAttached) return;
      input.dataset.acAttached = '1';
      input.removeAttribute('list');
      const listEl = document.createElement('div');
      listEl.className = 'ac-list';
      document.body.appendChild(listEl);
      let activeIdx = -1;
      let currentMatches = [];

      function hide() {{
        listEl.style.display = 'none';
        activeIdx = -1;
      }}

      function pick(opt) {{
        input.value = opt.value;
        hide();
        if (onPick) onPick(opt);
      }}

      function render() {{
        const q = normalizeText(input.value);
        const all = getOptions() || [];
        currentMatches = (q ? all.filter(opt => normalizeText(opt.value).includes(q)) : all).slice(0, 30);
        if (currentMatches.length === 0) {{
          hide();
          return;
        }}
        const rect = input.getBoundingClientRect();
        listEl.style.left = rect.left + 'px';
        listEl.style.top = (rect.bottom + 2) + 'px';
        listEl.style.width = Math.max(rect.width, 200) + 'px';
        listEl.innerHTML = '';
        activeIdx = -1;
        currentMatches.forEach((opt, idx) => {{
          const item = document.createElement('div');
          item.className = 'ac-item';
          item.innerHTML = `<span>${{escapeHtml(opt.value)}}</span>${{opt.sub ? `<span class="ac-sub">${{escapeHtml(opt.sub)}}</span>` : ''}}`;
          item.addEventListener('mousedown', (e) => {{
            e.preventDefault();
            pick(opt);
          }});
          listEl.appendChild(item);
        }});
        listEl.style.display = 'block';
      }}

      input.addEventListener('input', render);
      input.addEventListener('focus', render);
      input.addEventListener('blur', () => setTimeout(hide, 120));
      input.addEventListener('keydown', (e) => {{
        if (listEl.style.display === 'none') return;
        const items = listEl.querySelectorAll('.ac-item');
        if (e.key === 'ArrowDown') {{
          e.preventDefault();
          activeIdx = Math.min(activeIdx + 1, items.length - 1);
          items.forEach((el, i) => el.classList.toggle('active', i === activeIdx));
        }} else if (e.key === 'ArrowUp') {{
          e.preventDefault();
          activeIdx = Math.max(activeIdx - 1, 0);
          items.forEach((el, i) => el.classList.toggle('active', i === activeIdx));
        }} else if (e.key === 'Enter' && activeIdx >= 0 && currentMatches[activeIdx]) {{
          e.preventDefault();
          pick(currentMatches[activeIdx]);
        }} else if (e.key === 'Escape') {{
          hide();
        }}
      }});
    }}

    const mealItemEl = document.getElementById('meal-item');
    if (mealItemEl) {{
      attachAutocomplete(
        mealItemEl,
        () => {{
          const type = document.getElementById('meal-item-type')?.value;
          return type === 'recipe'
            ? allRecipes.map(r => ({{ value: r.name, sub: `${{r.kcal || 0}} kcal` }}))
            : allIngredients.map(i => ({{ value: i.name, sub: `${{i.unit}} | ${{i.kcal || 0}} kcal` }}));
        }},
        () => onMealItemInput()
      );
    }}

    function onMealItemInput() {{
      const val = normalizeText(document.getElementById('meal-item').value);
      const type = document.getElementById('meal-item-type').value;
      const unitEl = document.getElementById('meal-unit');
      if (type === 'recipe') {{
        if (unitEl) unitEl.value = 'u';
      }} else if (type === 'ingredient') {{
        const matched = allIngredients.find(i => normalizeText(i.name) === val);
        if (matched && matched.unit && unitEl) {{
          unitEl.value = matched.unit;
        }}
      }}
    }}

    function updateRecipeDatalist() {{
      const datalist = document.getElementById('recipe-ingredients-datalist');
      if (!datalist) return;
      datalist.innerHTML = '';
      allIngredients.forEach(i => {{
        const opt = document.createElement('option');
        opt.value = i.name;
        opt.label = `${{i.unit}} | ${{i.kcal || 0}} kcal`;
        datalist.appendChild(opt);
      }});
    }}

    function onRecipeItemInput(input) {{
      const val = normalizeText(input.value);
      const matched = allIngredients.find(i => normalizeText(i.name) === val);
      if (matched && matched.unit) {{
        const tr = input.closest('tr');
        if (tr) {{
          const unitSelect = tr.querySelector('.rec-item-unit');
          if (unitSelect) unitSelect.value = matched.unit;
        }}
      }}
    }}

    // INGREDIENTS CATALOG & EDIT
    async function fetchIngredientsList() {{
      const tbody = document.getElementById('ingredients-catalog-body');
      const emptyMsg = document.getElementById('ingredients-catalog-empty');
      if (!tbody) return;
      try {{
        const resp = await fetch('/api/list_ingredients');
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();
        if (data.status === 'ok') {{
          allIngredients = data.ingredients || [];
          renderIngredientsTable(allIngredients);
          updateRecipeDatalist();
          updateMealDatalist();
        }}
      }} catch (err) {{
        tbody.innerHTML = `<tr><td colspan="9" style="color: var(--text-muted); text-align: center;">No se pudo conectar con el catálogo de ingredientes (${{err.message}}).</td></tr>`;
      }}
    }}

    function renderIngredientsTable(list) {{
      const tbody = document.getElementById('ingredients-catalog-body');
      const suppTbody = document.getElementById('supplements-catalog-body');
      const emptyMsg = document.getElementById('ingredients-catalog-empty');
      if (!tbody) return;
      tbody.innerHTML = '';

      const regularList = (list || []).filter(i => !i.is_supplement);
      const supplementList = (list || []).filter(i => i.is_supplement);

      if (regularList.length === 0) {{
        if (emptyMsg) emptyMsg.style.display = 'block';
      }} else {{
        if (emptyMsg) emptyMsg.style.display = 'none';
        regularList.forEach(ing => {{
          const tr = document.createElement('tr');
          const badge = ing.provisional
            ? '<span class="badge" style="background:#78350f; color:#fde68a;">Provisional</span>'
            : '<span class="badge badge-ok">Confirmado</span>';
          const priceStr = ing.price ? `${{parseFloat(ing.price).toFixed(2)}} €` : '-';
          tr.innerHTML = `
            <td><strong>${{escapeHtml(ing.name)}}</strong></td>
            <td>${{escapeHtml(ing.unit)}}</td>
            <td>${{ing.kcal || 0}}</td>
            <td>${{ing.protein || 0}}</td>
            <td>${{ing.carbs || 0}}</td>
            <td>${{ing.fat || 0}}</td>
            <td style="white-space: nowrap;">${{priceStr}}</td>
            <td>${{badge}}</td>
            <td style="white-space: nowrap;">
              <button type="button" class="btn btn-secondary btn-sm" onclick="startEditIngredient(${{ing.id}})">✏️ Editar</button>
              <button type="button" class="btn btn-secondary btn-sm" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border-color: rgba(239, 68, 68, 0.3); margin-left: 0.35rem;" onclick="deleteIngredient(${{ing.id}}, '${{escapeHtml(ing.name)}}')">🗑️ Eliminar</button>
            </td>
          `;
          tbody.appendChild(tr);
        }});
      }}

      if (suppTbody) {{
        suppTbody.innerHTML = '';
        const waterTr = document.createElement('tr');
        waterTr.innerHTML = `
          <td><strong>💧 Agua (Consumo diario)</strong></td>
          <td>3 L / día</td>
          <td>0</td>
          <td>0</td>
          <td>0</td>
          <td>0</td>
          <td style="white-space: nowrap;">1.25 €</td>
          <td><span class="badge badge-info">💧 Agua</span></td>
          <td style="color: var(--text-muted); font-size: var(--fs-md); white-space: nowrap;">Fijo diario</td>
        `;
        suppTbody.appendChild(waterTr);

        const catalogCreatina = (supplementList || []).find(i => normalizeText(i.name) === 'creatina');
        const creatUnit = catalogCreatina ? (catalogCreatina.unit === 'u' ? '1 u / día' : `5 ${{escapeHtml(catalogCreatina.unit)}} / día`) : '1 u (5g) / día';
        const creatPrice = catalogCreatina
          ? (catalogCreatina.unit === 'u' ? (catalogCreatina.price || 0) : ((catalogCreatina.price || 0) * 5 / 100))
          : 0.30;
        const creatTr = document.createElement('tr');
        creatTr.innerHTML = `
          <td><strong>💊 Creatina (Consumo diario)</strong></td>
          <td style="white-space: nowrap;">${{creatUnit}}</td>
          <td>${{catalogCreatina ? (catalogCreatina.kcal || 0) : 0}}</td>
          <td>${{catalogCreatina ? (catalogCreatina.protein || 0) : 0}}</td>
          <td>${{catalogCreatina ? (catalogCreatina.carbs || 0) : 0}}</td>
          <td>${{catalogCreatina ? (catalogCreatina.fat || 0) : 0}}</td>
          <td style="white-space: nowrap;">${{creatPrice.toFixed(2)}} €</td>
          <td><span class="badge badge-info">💊 Diario</span></td>
          <td style="color: var(--text-muted); font-size: var(--fs-md); white-space: nowrap;">Activo por defecto</td>
        `;
        suppTbody.appendChild(creatTr);

        supplementList.forEach(ing => {{
          const tr = document.createElement('tr');
          const priceStr = ing.price ? `${{parseFloat(ing.price).toFixed(2)}} €` : '-';
          tr.innerHTML = `
            <td><strong>💊 ${{escapeHtml(ing.name)}}</strong></td>
            <td>${{escapeHtml(ing.unit)}}</td>
            <td>${{ing.kcal || 0}}</td>
            <td>${{ing.protein || 0}}</td>
            <td>${{ing.carbs || 0}}</td>
            <td>${{ing.fat || 0}}</td>
            <td style="white-space: nowrap;">${{priceStr}}</td>
            <td><span class="badge badge-warning">💊 Suplemento</span></td>
            <td style="white-space: nowrap;">
              <button type="button" class="btn btn-secondary btn-sm" onclick="startEditIngredient(${{ing.id}})">✏️ Editar</button>
              <button type="button" class="btn btn-secondary btn-sm" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border-color: rgba(239, 68, 68, 0.3); margin-left: 0.35rem;" onclick="deleteIngredient(${{ing.id}}, '${{escapeHtml(ing.name)}}')">🗑️ Eliminar</button>
            </td>
          `;
          suppTbody.appendChild(tr);
        }});
      }}
    }}

    async function deleteIngredient(id, name) {{
      if (!confirm(`¿Seguro que deseas eliminar el ingrediente "${{name}}"?`)) return;
      try {{
        const res = await fetch('/api/delete_ingredient', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ ingredient_id: id }})
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          showToast(`Ingrediente "${{name}}" eliminado correctamente.`, 'ok');
          if (editingIngredientId === id) cancelEditIngredient();
          await fetchIngredientsList();
        }} else {{
          const msg = data.code === 'dependency'
            ? `No se puede eliminar "${{name}}": está siendo utilizado en una o más recetas.`
            : (data.message || 'Error al eliminar');
          showToast(msg, 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión al eliminar: ${{err.message}}`, 'error');
      }}
    }}

    function filterIngredients() {{
      const query = normalizeText(document.getElementById('ing-search-input').value);
      const filtered = allIngredients.filter(i => normalizeText(i.name).includes(query));
      renderIngredientsTable(filtered);
    }}

    function startEditIngredient(id) {{
      const ing = allIngredients.find(i => i.id === id);
      if (!ing) return;
      editingIngredientId = id;
      document.getElementById('ing-name').value = ing.name || '';
      document.getElementById('ing-unit').value = ing.unit || 'gr';
      document.getElementById('ing-kcal').value = ing.kcal !== undefined ? ing.kcal : 0;
      document.getElementById('ing-protein').value = ing.protein !== undefined ? ing.protein : 0;
      document.getElementById('ing-carbs').value = ing.carbs !== undefined ? ing.carbs : 0;
      document.getElementById('ing-fat').value = ing.fat !== undefined ? ing.fat : 0;
      document.getElementById('ing-price').value = ing.price !== undefined ? ing.price : 0;
      const suppEl = document.getElementById('ing-is-supplement');
      if (suppEl) suppEl.checked = !!ing.is_supplement;

      document.getElementById('ing-edit-label').textContent = ing.name;
      document.getElementById('ing-edit-id').textContent = id;
      document.getElementById('ing-edit-banner').style.display = 'flex';
      document.getElementById('btn-submit-ingredient').textContent = 'Actualizar Ingrediente';
      document.getElementById('btn-cancel-ingredient').style.display = 'inline-block';
      document.getElementById('form-ingredient').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }}

    function cancelEditIngredient() {{
      editingIngredientId = null;
      document.getElementById('form-ingredient').reset();
      const suppEl = document.getElementById('ing-is-supplement');
      if (suppEl) suppEl.checked = false;
      document.getElementById('ing-edit-banner').style.display = 'none';
      document.getElementById('btn-submit-ingredient').textContent = 'Guardar Ingrediente';
      document.getElementById('btn-cancel-ingredient').style.display = 'none';
    }}

    // RECIPES CATALOG & EDIT
    async function fetchRecipesList() {{
      const tbody = document.getElementById('recipes-catalog-body');
      const emptyMsg = document.getElementById('recipes-catalog-empty');
      if (!tbody) return;
      try {{
        const resp = await fetch('/api/list_recipes');
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();
        if (data.status === 'ok') {{
          allRecipes = data.recipes || [];
          renderRecipesTable(allRecipes);
          updateMealDatalist();
        }}
      }} catch (err) {{
        tbody.innerHTML = `<tr><td colspan="6" style="color: var(--text-muted); text-align: center;">No se pudo conectar con el catálogo de recetas (${{err.message}}).</td></tr>`;
      }}
    }}

    function renderRecipesTable(list) {{
      const tbody = document.getElementById('recipes-catalog-body');
      const emptyMsg = document.getElementById('recipes-catalog-empty');
      if (!tbody) return;
      tbody.innerHTML = '';
      if (!list || list.length === 0) {{
        if (emptyMsg) emptyMsg.style.display = 'block';
        return;
      }}
      if (emptyMsg) emptyMsg.style.display = 'none';
      list.forEach(rec => {{
        const tr = document.createElement('tr');
        const itemsStr = (rec.items && rec.items.length > 0)
          ? rec.items.map(it => `${{it.quantity}}${{it.unit}} ${{escapeHtml(it.name || ('Ingrediente #' + it.ingredient_id))}}`).join(', ')
          : '<em style="color: var(--text-muted);">Sin ingredientes / Opaca</em>';
        const kcalStr = rec.kcal !== null && rec.kcal !== undefined ? rec.kcal : '-';
        const p = rec.protein !== null && rec.protein !== undefined ? rec.protein : 0;
        const c = rec.carbs !== null && rec.carbs !== undefined ? rec.carbs : 0;
        const f = rec.fat !== null && rec.fat !== undefined ? rec.fat : 0;
        const macrosStr = `${{p}}g / ${{c}}g / ${{f}}g`;
        const priceStr = rec.price ? `${{parseFloat(rec.price).toFixed(2)}} €` : '-';

        tr.innerHTML = `
          <td><strong>${{escapeHtml(rec.name)}}</strong></td>
          <td style="max-width: 250px; font-size: var(--fs-md); color: var(--text-muted);">${{itemsStr}}</td>
          <td>${{kcalStr}}</td>
          <td>${{macrosStr}}</td>
          <td>${{priceStr}}</td>
          <td style="white-space: nowrap;">
            <button type="button" class="btn btn-secondary btn-sm" onclick="startEditRecipe(${{rec.id}})">✏️ Editar</button>
            <button type="button" class="btn btn-secondary btn-sm" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border-color: rgba(239, 68, 68, 0.3); margin-left: 0.35rem;" onclick="deleteRecipe(${{rec.id}}, '${{escapeHtml(rec.name)}}')">🗑️ Eliminar</button>
          </td>
        `;
        tbody.appendChild(tr);
      }});
    }}

    async function deleteRecipe(id, name) {{
      if (!confirm(`¿Seguro que deseas eliminar la receta "${{name}}"?`)) return;
      try {{
        const res = await fetch('/api/delete_recipe', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ recipe_id: id }})
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          showToast(`Receta "${{name}}" eliminada correctamente.`, 'ok');
          if (editingRecipeId === id) cancelEditRecipe();
          await fetchRecipesList();
        }} else {{
          showToast(data.message || 'Error al eliminar receta', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión al eliminar: ${{err.message}}`, 'error');
      }}
    }}

    function filterRecipes() {{
      const query = normalizeText(document.getElementById('recipe-search-input').value);
      const filtered = allRecipes.filter(r => normalizeText(r.name).includes(query));
      renderRecipesTable(filtered);
    }}

    function startEditRecipe(id) {{
      const rec = allRecipes.find(r => r.id === id);
      if (!rec) return;
      editingRecipeId = id;
      document.getElementById('recipe-name').value = rec.name || '';

      const tbody = document.querySelector('#recipe-items-table tbody');
      tbody.innerHTML = '';
      if (rec.items && rec.items.length > 0) {{
        rec.items.forEach(it => {{
          addRecipeRow(it.name || ('Ingrediente #' + it.ingredient_id), it.quantity, it.unit);
        }});
      }} else {{
        addRecipeRow('', 100, 'gr');
      }}

      document.getElementById('recipe-edit-label').textContent = rec.name;
      document.getElementById('recipe-edit-id').textContent = id;
      document.getElementById('recipe-edit-banner').style.display = 'flex';
      document.getElementById('btn-submit-recipe').textContent = 'Actualizar Receta';
      document.getElementById('btn-cancel-recipe').style.display = 'inline-block';
      document.getElementById('form-recipe').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }}

    function cancelEditRecipe() {{
      editingRecipeId = null;
      document.getElementById('form-recipe').reset();
      const tbody = document.querySelector('#recipe-items-table tbody');
      tbody.innerHTML = '';
      addRecipeRow('', 100, 'gr');
      document.getElementById('recipe-edit-banner').style.display = 'none';
      document.getElementById('btn-submit-recipe').textContent = 'Guardar Receta';
      document.getElementById('btn-cancel-recipe').style.display = 'none';
    }}

    // EXERCISES CATALOG & PR TRACKING
    let allExercises = [];

    async function fetchExercisesList() {{
      const tbody = document.getElementById('exercises-catalog-body');
      const emptyMsg = document.getElementById('exercises-catalog-empty');
      if (!tbody) return;
      try {{
        const resp = await fetch('/api/list_exercises?include_prs=true');
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();
        if (data.status === 'ok') {{
          allExercises = data.exercises || [];
          renderExercisesTable(allExercises);
          updateExerciseDatalist();
          updateExerciseGroupFilter();
          refreshAllWorkoutExerciseRefs();
        }}
      }} catch (err) {{
        tbody.innerHTML = `<tr><td colspan="6" style="color: var(--text-muted); text-align: center;">No se pudo conectar con el catálogo de ejercicios (${{err.message}}).</td></tr>`;
      }}
    }}

    function updateExerciseDatalist() {{
      let dl = document.getElementById('exercises-datalist');
      if (!dl) {{
        dl = document.createElement('datalist');
        dl.id = 'exercises-datalist';
        document.body.appendChild(dl);
      }}
      dl.innerHTML = '';
      allExercises.forEach(ex => {{
        const opt = document.createElement('option');
        opt.value = ex.name;
        dl.appendChild(opt);
      }});

      // Muscle group datalists: predefined options + unique groups present in the catalog
      const groups = allMuscleGroupOptions();
      let muscleDl = document.getElementById('exercise-muscle-datalist');
      if (!muscleDl) {{
        muscleDl = document.createElement('datalist');
        muscleDl.id = 'exercise-muscle-datalist';
        document.body.appendChild(muscleDl);
      }}
      muscleDl.innerHTML = '';
      groups.forEach(g => {{
        const opt = document.createElement('option');
        opt.value = g;
        muscleDl.appendChild(opt);
      }});
      let gdl = document.getElementById('muscle-group-datalist');
      if (!gdl) {{
        gdl = document.createElement('datalist');
        gdl.id = 'muscle-group-datalist';
        document.body.appendChild(gdl);
      }}
      gdl.innerHTML = '';
      groups.forEach(g => {{
        const opt = document.createElement('option');
        opt.value = g;
        gdl.appendChild(opt);
      }});
    }}

    const DEFAULT_MUSCLE_GROUPS = ['Pecho', 'Hombro', 'Biceps', 'Triceps', 'Espalda', 'Pierna'];

    function allMuscleGroupOptions() {{
      const seen = new Set();
      const opts = [];
      DEFAULT_MUSCLE_GROUPS.forEach(g => {{
        const key = normalizeText(g);
        if (!seen.has(key)) {{
          seen.add(key);
          opts.push(g);
        }}
      }});
      catalogGroups().forEach(g => {{
        const key = normalizeText(g);
        if (key !== 'unknown' && !seen.has(key)) {{
          seen.add(key);
          opts.push(g);
        }}
      }});
      return opts;
    }}

    function catalogGroups() {{
      const seen = new Set();
      const groups = [];
      allExercises.forEach(ex => {{
        const raw = (ex.muscle_group || '').trim();
        const g = normalizeText(raw);
        if (g && !seen.has(g)) {{
          seen.add(g);
          groups.push(raw);
        }}
      }});
      groups.sort((a, b) => a.toLowerCase().localeCompare(b.toLowerCase()));
      return groups;
    }}

    function updateExerciseGroupFilter() {{
      const sel = document.getElementById('exercise-group-filter');
      if (!sel) return;
      const current = sel.value;
      const groups = catalogGroups();
      const values = new Set(groups.map(g => normalizeText(g)));
      sel.innerHTML = '<option value="">Todos los grupos</option>';
      groups.forEach(g => {{
        const opt = document.createElement('option');
        opt.value = g;
        opt.textContent = normalizeText(g) === 'unknown' ? 'Otros' : g;
        sel.appendChild(opt);
      }});
      if (current && values.has(normalizeText(current))) sel.value = current;
    }}

    function filterExercises() {{
      const search = normalizeText(document.getElementById('exercise-search-input')?.value);
      const group = normalizeText(document.getElementById('exercise-group-filter')?.value);

      const filtered = allExercises.filter(ex => {{
        const matchSearch = !search || (ex.name && normalizeText(ex.name).includes(search));
        const matchGroup = !group || (ex.muscle_group && normalizeText(ex.muscle_group) === group);
        return matchSearch && matchGroup;
      }});
      renderExercisesTable(filtered);
    }}

    function renderExercisesTable(list) {{
      const tbody = document.getElementById('exercises-catalog-body');
      const emptyMsg = document.getElementById('exercises-catalog-empty');
      if (!tbody) return;
      tbody.innerHTML = '';
      if (!list || list.length === 0) {{
        if (emptyMsg) emptyMsg.style.display = 'block';
        return;
      }}
      if (emptyMsg) emptyMsg.style.display = 'none';

      list.forEach(ex => {{
        const tr = document.createElement('tr');
        const muscle = ex.muscle_group && ex.muscle_group !== 'unknown' ? ex.muscle_group : 'General';

        let typeBadge = '<span class="badge badge-info">Peso/Reps</span>';
        if (ex.type === 'time') {{
          typeBadge = '<span class="badge" style="background: #1e3a8a; color: #93c5fd;">Tiempo</span>';
        }} else if (ex.type === 'distance') {{
          typeBadge = '<span class="badge" style="background: #4c1d95; color: #c4b5fd;">Distancia</span>';
        }}

        let prHtml = '<span style="color: var(--text-muted);">-</span>';
        let prSetHtml = '<span style="color: var(--text-muted);">-</span>';
        let maxWeightHtml = '<span style="color: var(--text-muted);">-</span>';

        if (ex.pr) {{
          if (ex.pr.estimated_1rm) {{
            const e1rmDate = ex.pr.estimated_1rm_date ? `<span style="font-size: var(--fs-xs); color: var(--text-muted); white-space: nowrap;">${{escapeHtml(ex.pr.estimated_1rm_date)}}</span>` : '';
            prHtml = `
              <div style="display: inline-flex; align-items: center; gap: 6px; white-space: nowrap;">
                <span class="badge badge-ok">🏆 ${{ex.pr.estimated_1rm}} kg</span>
                ${{e1rmDate}}
              </div>
            `;
          }}
          if (ex.pr.estimated_1rm_weight !== undefined && ex.pr.estimated_1rm_weight !== null) {{
            const e1rmSetDate = ex.pr.estimated_1rm_date ? `<span style="font-size: var(--fs-xs); color: var(--text-muted); white-space: nowrap;">${{escapeHtml(ex.pr.estimated_1rm_date)}}</span>` : '';
            prSetHtml = `
              <div style="display: inline-flex; align-items: center; gap: 6px; white-space: nowrap;">
                <span class="badge badge-info">⚡ ${{ex.pr.estimated_1rm_weight}}×${{ex.pr.estimated_1rm_reps || 1}}</span>
                ${{e1rmSetDate}}
              </div>
            `;
          }}
          if (ex.pr.max_weight !== undefined && ex.pr.max_weight !== null) {{
            const maxDate = ex.pr.max_weight_date ? `<span style="font-size: var(--fs-xs); color: var(--text-muted); white-space: nowrap;">${{escapeHtml(ex.pr.max_weight_date)}}</span>` : '';
            const maxSetsSuffix = ex.pr.max_weight_sets && ex.pr.max_weight_sets > 1 ? ` (${{ex.pr.max_weight_sets}})` : '';
            maxWeightHtml = `
              <div style="display: inline-flex; align-items: center; gap: 6px; white-space: nowrap;">
                <span class="badge badge-warning">💪 ${{ex.pr.max_weight}}×${{ex.pr.max_weight_reps || 1}}${{maxSetsSuffix}}</span>
                ${{maxDate}}
              </div>
            `;
          }}
        }}

        const muscleValue = (ex.muscle_group || 'unknown');
        const muscleKey = normalizeText(muscleValue);
        const groupOpts = allMuscleGroupOptions();
        const muscleSelectOpts = groupOpts.map(g =>
          `<option value="${{escapeHtml(g)}}"${{normalizeText(g) === muscleKey ? ' selected' : ''}}>${{escapeHtml(g)}}</option>`
        ).join('') + `<option value="unknown"${{muscleKey === 'unknown' ? ' selected' : ''}}>Otros</option>`;

        tr.innerHTML = `
          <td><strong style="color: var(--text); font-size: var(--fs-lg);">${{escapeHtml(ex.name)}}</strong></td>
          <td><span class="badge" style="background: #334155; color: #cbd5e1; text-transform: capitalize;">${{escapeHtml(muscle)}}</span></td>
          <td>${{typeBadge}}</td>
          <td>${{prHtml}}</td>
          <td>${{prSetHtml}}</td>
          <td>${{maxWeightHtml}}</td>
          <td>
            <div style="display: flex; gap: 4px; align-items: center;">
              <select class="ex-edit-muscle" style="width: 92px; padding: 3px 4px; font-size: 0.78rem;">
                ${{muscleSelectOpts}}
              </select>
              <select class="ex-edit-type" style="width: 84px; padding: 3px 4px; font-size: 0.78rem;">
                <option value="weight_reps"${{ex.type === 'weight_reps' ? ' selected' : ''}}>Peso/Reps</option>
                <option value="time"${{ex.type === 'time' ? ' selected' : ''}}>Tiempo</option>
                <option value="distance"${{ex.type === 'distance' ? ' selected' : ''}}>Distancia</option>
              </select>
              <button type="button" class="btn btn-sm btn-secondary" style="padding: 3px 6px; font-size: 0.78rem;" onclick="saveExerciseEdit(${{ex.id}}, this)">💾</button>
            </div>
          </td>
        `;
        tbody.appendChild(tr);
      }});
    }}

    function toggleNewExerciseForm(force) {{
      const container = document.getElementById('exercise-create-container');
      if (!container) return;
      const isVisible = container.style.display !== 'none';
      const show = force !== undefined ? force : !isVisible;
      container.style.display = show ? 'block' : 'none';
      if (show) {{
        document.getElementById('new-exercise-name')?.focus();
      }}
    }}

    async function saveExerciseEdit(exerciseId, btn) {{
      const tr = btn ? btn.closest('tr') : null;
      if (!tr) return;
      const muscleInput = tr.querySelector('.ex-edit-muscle');
      const typeSelect = tr.querySelector('.ex-edit-type');
      const payload = {{
        exercise_id: exerciseId,
        muscle_group: (muscleInput ? muscleInput.value.trim() : '') || 'unknown',
        type: typeSelect ? typeSelect.value : 'weight_reps'
      }};
      const original = btn.textContent;
      btn.disabled = true;
      btn.textContent = '...';
      try {{
        const resp = await fetch('/api/update_exercise', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify(payload)
        }});
        const data = await resp.json();
        if (data.status === 'ok') {{
          btn.textContent = '✅';
          await fetchExercisesList();
        }} else {{
          btn.textContent = '❌';
        }}
      }} catch (err) {{
        btn.textContent = '❌';
      }}
      setTimeout(() => {{
        btn.textContent = original;
        btn.disabled = false;
      }}, 1500);
    }}

    async function submitNewExercise(e) {{
      e.preventDefault();
      const name = (document.getElementById('new-exercise-name')?.value || '').trim();
      const muscle = (document.getElementById('new-exercise-muscle')?.value || '').trim() || 'unknown';
      const type = document.getElementById('new-exercise-type')?.value || 'weight_reps';

      if (!name) return;
      const payload = {{ name: name, muscle_group: muscle, type: type }};
      const prompt = `Crea el ejercicio "${{name}}" (grupo: ${{muscle}}, tipo: ${{type}})`;
      const res = await executeAction('create_exercise', payload, 'exercise-create-result', prompt);
      if (res && res.status === 'ok') {{
        document.getElementById('form-create-exercise').reset();
        setTimeout(() => toggleNewExerciseForm(false), 1200);
        await fetchExercisesList();
      }}
    }}

    // Form handlers
    function submitMeal(e) {{
      e.preventDefault();
      const rawDate = document.getElementById('meal-date').value;
      const formattedDate = toBackendDate(rawDate);
      const payload = {{
        date: formattedDate,
        item_name: document.getElementById('meal-item').value,
        item_type: document.getElementById('meal-item-type').value,
        meal_type: document.getElementById('meal-eating-type').value,
        quantity: parseFloat(document.getElementById('meal-qty').value),
        unit: document.getElementById('meal-unit').value,
        async_sync: true
      }};
      const prompt = `Registra una comida (${{payload.meal_type}}) de ${{payload.quantity}} ${{payload.unit}} de ${{payload.item_name}} para la fecha ${{payload.date}}`;
      executeAction('register_meal', payload, 'meal-result', prompt);
    }}

    async function submitIngredient(e) {{
      e.preventDefault();
      const isUpdating = editingIngredientId !== null;
      const isSupplement = !!document.getElementById('ing-is-supplement')?.checked;
      const payload = {{
        name: document.getElementById('ing-name').value,
        unit: document.getElementById('ing-unit').value,
        kcal: parseFloat(document.getElementById('ing-kcal').value) || 0,
        protein: parseFloat(document.getElementById('ing-protein').value) || 0,
        carbs: parseFloat(document.getElementById('ing-carbs').value) || 0,
        fat: parseFloat(document.getElementById('ing-fat').value) || 0,
        price: parseFloat(document.getElementById('ing-price').value) || 0,
        is_supplement: isSupplement
      }};
      let toolName = 'create_ingredient';
      let prompt = `Crea el ingrediente ${{payload.name}} (${{payload.unit}}): ${{payload.kcal}} kcal, ${{payload.protein}}g P, ${{payload.carbs}}g C, ${{payload.fat}}g G`;
      if (isUpdating) {{
        toolName = 'update_ingredient';
        payload.ingredient_id = editingIngredientId;
        prompt = `Actualiza el ingrediente ID ${{editingIngredientId}} (${{payload.name}}): ${{payload.kcal}} kcal, ${{payload.protein}}g P, ${{payload.carbs}}g C, ${{payload.fat}}g G, ${{payload.price}}€`;
      }}
      const res = await executeAction(toolName, payload, 'ingredient-result', prompt);
      if (res && res.status === 'ok') {{
        await fetchIngredientsList();
        if (isUpdating) {{
          cancelEditIngredient();
        }}
      }}
    }}

    async function submitRecipe(e) {{
      e.preventDefault();
      const isUpdating = editingRecipeId !== null;
      const items = [];
      document.querySelectorAll('#recipe-items-table tbody tr').forEach(tr => {{
        items.push({{
          name: tr.querySelector('.rec-item-name').value,
          quantity: parseFloat(tr.querySelector('.rec-item-qty').value) || 0,
          unit: tr.querySelector('.rec-item-unit').value
        }});
      }});
      let toolName = 'create_recipe';
      const payload = {{
        name: document.getElementById('recipe-name').value,
        ingredients: items
      }};
      let prompt = `Crea la receta ${{payload.name}} con ingredientes: ` + items.map(i => `${{i.quantity}} ${{i.unit}} de ${{i.name}}`).join(', ');
      if (isUpdating) {{
        toolName = 'update_recipe';
        payload.recipe_id = editingRecipeId;
        prompt = `Actualiza la receta ID ${{editingRecipeId}} (${{payload.name}}) con ingredientes: ` + items.map(i => `${{i.quantity}} ${{i.unit}} de ${{i.name}}`).join(', ');
      }}
      const res = await executeAction(toolName, payload, 'recipe-result', prompt);
      if (res && res.status === 'ok') {{
        await fetchRecipesList();
        if (isUpdating) {{
          cancelEditRecipe();
        }}
      }}
    }}

    let workoutAutosaveTimer = null;
    let workoutAutosaveInFlight = false;
    let workoutAutosavePending = false;
    let lastSavedWorkoutFingerprint = null;
    let isHydratingWorkout = false;
    let lastHydratedWorkoutDate = null;
    let workoutHydrationSeq = 0;

    function getSelectedWorkoutDayStr() {{
      const raw = document.getElementById('workout-date')?.value || '';
      const datePart = raw ? raw.split('T')[0] : formatTodayIso(false);
      return toBackendDate(datePart) || toBackendDate(formatTodayIso(false));
    }}

    async function loadWorkoutForSelectedDate({{ force = false }} = {{}}) {{
      const container = document.getElementById('workout-exercises-container');
      const notesEl = document.getElementById('workout-notes');
      if (!container || !notesEl) return;

      const dateStr = getSelectedWorkoutDayStr();
      if (!force && dateStr === lastHydratedWorkoutDate) return;

      const seq = ++workoutHydrationSeq;
      if (workoutAutosaveTimer) {{
        clearTimeout(workoutAutosaveTimer);
        workoutAutosaveTimer = null;
      }}
      workoutAutosavePending = false;
      isHydratingWorkout = true;

      try {{
        const resp = await fetch(`/api/get_workouts_by_day?date=${{encodeURIComponent(dateStr)}}`);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();
        if (seq !== workoutHydrationSeq) return;
        if (!data || data.status !== 'ok') return;

        const sessions = data.sessions || [];
        const resEl = document.getElementById('workout-result');
        if (resEl) resEl.style.display = 'none';

        if (sessions.length === 0) {{
          notesEl.value = '';
          container.innerHTML = '';
          addExerciseBlock();
          lastSavedWorkoutFingerprint = null;
          lastHydratedWorkoutDate = dateStr;
          setWorkoutAutoSaveStatus('', 'muted');
          return;
        }}

        const session = sessions[sessions.length - 1];
        notesEl.value = session.notes || '';

        const grouped = [];
        const byEx = new Map();
        (session.sets || []).forEach(s => {{
          const exName = s.exercise || '';
          if (!exName) return;
          if (!byEx.has(exName)) {{
            const isTime = s.duration !== null && s.duration !== undefined && (s.reps === null || s.reps === undefined);
            const grp = {{ name: exName, mode: isTime ? 'time' : 'weight_reps', sets: [] }};
            byEx.set(exName, grp);
            grouped.push(grp);
          }}
          byEx.get(exName).sets.push(s);
        }});

        container.innerHTML = '';
        if (grouped.length === 0) {{
          addExerciseBlock();
          lastSavedWorkoutFingerprint = null;
          lastHydratedWorkoutDate = dateStr;
          setWorkoutAutoSaveStatus('', 'muted');
          return;
        }}

        grouped.forEach(grp => {{
          const block = addExerciseBlock('', grp.mode);
          const exInput = block ? block.querySelector('.ex-name') : null;
          if (exInput) exInput.value = grp.name;
          const tbody = block ? block.querySelector('.sets-table tbody') : null;
          if (tbody) tbody.innerHTML = '';
          grp.sets.forEach((s, idx) => {{
            if (grp.mode === 'time') {{
              const mins = s.duration !== null && s.duration !== undefined
                ? Math.round((Number(s.duration) / 60) * 100) / 100
                : '';
              addSetRow(block.id, idx + 1, '', '', mins);
            }} else {{
              const repsVal = s.reps !== null && s.reps !== undefined ? s.reps : '';
              const weightVal = s.weight !== null && s.weight !== undefined ? s.weight : '';
              const tr = addSetRow(block.id, idx + 1, repsVal, weightVal, '');
              const weightInput = tr ? tr.querySelector('.set-weight') : null;
              if (weightInput) updateSet1RM(weightInput);
            }}
          }});
          if (block) updateExerciseMaxWeightRef(block.id);
        }});

        lastSavedWorkoutFingerprint = getWorkoutPayloadFingerprint(buildWorkoutPayload({{ skipIncomplete: true }}));
        lastHydratedWorkoutDate = dateStr;
        setWorkoutAutoSaveStatus('✓ Entrenamiento cargado', 'ok');
      }} catch (err) {{
        // Keep current form untouched if offline/unreachable
      }} finally {{
        if (seq === workoutHydrationSeq) {{
          isHydratingWorkout = false;
        }}
      }}
    }}

    function formatTimeHHMM(dateObj = new Date()) {{
      const pad = n => String(n).padStart(2, '0');
      return `${{pad(dateObj.getHours())}}:${{pad(dateObj.getMinutes())}}`;
    }}

    function setWorkoutAutoSaveStatus(text, tone = 'muted') {{
      const el = document.getElementById('workout-autosave-status');
      if (!el) return;
      el.textContent = text || '';
      if (tone === 'ok') {{
        el.style.color = '#34d399';
      }} else if (tone === 'error') {{
        el.style.color = '#f87171';
      }} else {{
        el.style.color = 'var(--text-muted)';
      }}
    }}

    function getWorkoutPayloadFingerprint(payload) {{
      return JSON.stringify({{
        date: payload.date || '',
        notes: payload.notes || '',
        exercises: payload.exercises || []
      }});
    }}

    function buildWorkoutPayload({{ skipIncomplete = false }} = {{}}) {{
      const mergedByKey = new Map();
      document.querySelectorAll('#workout-exercises-container > div').forEach(div => {{
        const rawName = div.querySelector('.ex-name') ? div.querySelector('.ex-name').value : '';
        const exName = rawName.trim();
        if (skipIncomplete && !exName) return;

        const mode = div.querySelector('.ex-mode') ? div.querySelector('.ex-mode').value : 'weight_reps';
        const blockSets = [];

        div.querySelectorAll('.sets-table tbody tr').forEach(tr => {{
          const durInput = tr.querySelector('.set-duration-min');
          if (mode === 'time' || durInput) {{
            const durRaw = durInput ? String(durInput.value).trim() : '';
            if (skipIncomplete) {{
              if (durRaw === '') return;
              const mins = Number(durRaw);
              if (!Number.isFinite(mins) || mins <= 0) return;
              blockSets.push({{ duration: Math.max(1, Math.round(mins * 60)) }});
            }} else {{
              const mins = parseFloat(durRaw) || 1;
              blockSets.push({{ duration: Math.max(1, Math.round(mins * 60)) }});
            }}
          }} else {{
            const weightEl = tr.querySelector('.set-weight');
            const repsEl = tr.querySelector('.set-reps');
            const weightRaw = weightEl ? String(weightEl.value).trim() : '';
            const repsRaw = repsEl ? String(repsEl.value).trim() : '';
            if (skipIncomplete) {{
              if (weightRaw === '' || repsRaw === '') return;
              const weight = Number(weightRaw);
              const reps = Number(repsRaw);
              if (!Number.isFinite(weight) || weight < 0 || !Number.isInteger(reps) || reps < 1) return;
              blockSets.push({{ reps, weight }});
            }} else {{
              blockSets.push({{
                reps: parseInt(repsRaw, 10) || 1,
                weight: parseFloat(weightRaw) || 0
              }});
            }}
          }}
        }});

        if (skipIncomplete && blockSets.length === 0) return;

        const key = exName.toLowerCase();
        if (!mergedByKey.has(key)) {{
          mergedByKey.set(key, {{ name: exName || rawName, sets: [] }});
        }}
        const entry = mergedByKey.get(key);
        blockSets.forEach(s => {{
          entry.sets.push({{ set_number: entry.sets.length + 1, ...s }});
        }});
      }});

      const exercises = Array.from(mergedByKey.values());
      const rawDate = document.getElementById('workout-date').value;
      const formattedDate = rawDate ? toBackendDateTime(rawDate) : undefined;
      const notesVal = document.getElementById('workout-notes').value;
      return {{
        date: formattedDate,
        notes: notesVal || undefined,
        exercises
      }};
    }}

    function scheduleWorkoutAutoSave({{ immediate = false }} = {{}}) {{
      if (isHydratingWorkout) return;
      if (workoutAutosaveTimer) {{
        clearTimeout(workoutAutosaveTimer);
        workoutAutosaveTimer = null;
      }}
      if (immediate) {{
        flushWorkoutAutoSave();
      }} else {{
        workoutAutosaveTimer = setTimeout(() => {{
          workoutAutosaveTimer = null;
          flushWorkoutAutoSave();
        }}, 700);
      }}
    }}

    async function flushWorkoutAutoSave() {{
      if (isHydratingWorkout) return;
      if (workoutAutosaveTimer) {{
        clearTimeout(workoutAutosaveTimer);
        workoutAutosaveTimer = null;
      }}
      if (workoutAutosaveInFlight) {{
        workoutAutosavePending = true;
        return;
      }}

      workoutAutosaveInFlight = true;
      try {{
        do {{
          workoutAutosavePending = false;
          if (isHydratingWorkout) break;
          const payload = buildWorkoutPayload({{ skipIncomplete: true }});
          if (!payload.exercises || payload.exercises.length === 0) break;

          const fingerprint = getWorkoutPayloadFingerprint(payload);
          if (fingerprint === lastSavedWorkoutFingerprint) break;

          setWorkoutAutoSaveStatus('Guardando...', 'muted');
          try {{
            const resp = await fetch('/api/register_workout', {{
              method: 'POST',
              headers: {{ 'Content-Type': 'application/json' }},
              body: JSON.stringify(payload)
            }});
            if (!resp.ok) throw new Error('HTTP ' + resp.status);
            const data = await resp.json();
            if (data.status !== 'ok') {{
              throw new Error(data.message || data.code || 'Error desconocido');
            }}
            lastSavedWorkoutFingerprint = fingerprint;
            lastHydratedWorkoutDate = getSelectedWorkoutDayStr();
            setWorkoutAutoSaveStatus(`✓ Guardado automáticamente ${{formatTimeHHMM()}}`, 'ok');
            fetchExercisesList().catch(() => {{}});
          }} catch (err) {{
            setWorkoutAutoSaveStatus('⚠️ Error al autoguardar', 'error');
          }}
        }} while (workoutAutosavePending);
      }} finally {{
        workoutAutosaveInFlight = false;
      }}
    }}

    async function submitWorkout(e) {{
      e.preventDefault();
      if (workoutAutosaveTimer) {{
        clearTimeout(workoutAutosaveTimer);
        workoutAutosaveTimer = null;
      }}
      workoutAutosavePending = false;
      const payload = buildWorkoutPayload({{ skipIncomplete: false }});
      const prompt = `Registra entrenamiento: ` + payload.exercises.map(ex => `${{ex.name}} (${{ex.sets.length}} series)`).join(', ');
      const res = await executeAction('register_workout', payload, 'workout-result', prompt);
      if (res && res.status === 'ok') {{
        lastSavedWorkoutFingerprint = getWorkoutPayloadFingerprint(buildWorkoutPayload({{ skipIncomplete: true }}));
        lastHydratedWorkoutDate = getSelectedWorkoutDayStr();
        setWorkoutAutoSaveStatus(`✓ Guardado ${{formatTimeHHMM()}}`, 'ok');
        await fetchExercisesList();
      }}
    }}

    async function fetchSummary() {{
      const rawDate = document.getElementById('summary-date').value;
      const date = toBackendDate(rawDate) || toBackendDate(formatTodayIso(false));
      const resEl = document.getElementById('summary-result');

      try {{
        const [mealResp, woResp, healthResp] = await Promise.all([
          fetch(`/api/get_day_summary?date=${{date}}`).catch(() => null),
          fetch(`/api/get_workouts_by_day?date=${{date}}`).catch(() => null),
          fetch(`/api/get_health_metrics?date=${{date}}`).catch(() => null)
        ]);

        const mealData = mealResp && mealResp.ok ? await mealResp.json() : null;
        const woData = woResp && woResp.ok ? await woResp.json() : null;
        const healthData = healthResp && healthResp.ok ? await healthResp.json() : null;

        if (mealData && mealData.status === 'ok') {{
          renderSummaryNutrition(mealData);
          populateGoalProfiles(mealData.goal_profiles || null);
          renderSummaryMeals(mealData.meals || [], mealData.spend || 0);
          renderSummaryWaterAndSupplements(mealData.water_and_supplements || null, mealData.meals || []);
        }} else {{
          renderSummaryNutrition({{}});
          renderSummaryMeals([], 1.25);
          renderSummaryWaterAndSupplements(null, []);
        }}

        if (woData && woData.status === 'ok') {{
          renderSummaryWorkouts(woData.sessions || []);
        }} else {{
          renderSummaryWorkouts([]);
        }}

        if (healthData && healthData.status === 'ok') {{
          renderSummaryHealth(healthData, date);
        }} else {{
          renderSummaryHealth(null, date);
        }}

        resEl.style.display = 'none';
      }} catch (err) {{
        resEl.style.display = 'flex';
        resEl.style.background = '#3b1d04';
        resEl.style.color = '#fed7aa';
        resEl.innerHTML = `ℹ️ Consulta con Hermes: <code>Dame el resumen del día ${{date}}</code> (${{err.message}})`;
      }}
    }}

    let currentSummaryIsDayOff = false;
    let goalProfilesState = null;
    let currentGoalProfile = 'bulk';

    const GOAL_PROFILE_LABELS = {{ bulk: '💪 Bulk', cut: '🔥 Cut', maintain: '⚖️ Maintain' }};

    function toggleGoalProfilesPanel(force) {{
      const panel = document.getElementById('goal-profiles-panel');
      if (!panel) return;
      const show = force !== undefined ? force : panel.style.display === 'none';
      panel.style.display = show ? 'block' : 'none';
    }}

    function selectGoalProfile(profile) {{
      currentGoalProfile = profile;
      renderGoalProfileTabs();
      populateGoalForms();
    }}

    function renderGoalProfileTabs() {{
      const active = goalProfilesState ? goalProfilesState.active_profile : null;
      for (const p of ['bulk', 'cut', 'maintain']) {{
        const tab = document.getElementById(`goal-tab-${{p}}`);
        if (!tab) continue;
        const isSelected = p === currentGoalProfile;
        const isActive = p === active;
        tab.className = 'btn btn-sm ' + (isSelected ? 'btn-primary' : 'btn-secondary');
        tab.textContent = GOAL_PROFILE_LABELS[p] + (isActive ? ' ✓' : '');
      }}
      const badge = document.getElementById('goal-active-badge');
      if (badge) {{
        badge.textContent = active ? `Activo: ${{GOAL_PROFILE_LABELS[active] || active}}` : '';
      }}
      const label = document.getElementById('goal-active-label');
      if (label) {{
        label.textContent = active ? `(${{GOAL_PROFILE_LABELS[active] || active}})` : '';
      }}
      const activateBtn = document.getElementById('btn-activate-profile');
      if (activateBtn) {{
        activateBtn.style.display = active !== currentGoalProfile ? 'inline-block' : 'none';
      }}
      const nameTr = document.getElementById('goal-form-profile-name');
      const nameOff = document.getElementById('goal-form-profile-name-off');
      const label2 = GOAL_PROFILE_LABELS[currentGoalProfile] || currentGoalProfile;
      if (nameTr) nameTr.textContent = `(${{label2}})`;
      if (nameOff) nameOff.textContent = `(${{label2}})`;
    }}

    function populateGoalForms() {{
      const slot = goalProfilesState && goalProfilesState.profiles
        ? goalProfilesState.profiles[currentGoalProfile]
        : null;
      const tr = slot ? slot.training : null;
      const off = slot ? slot.day_off : null;
      const fill = (prefix, src) => {{
        const k = document.getElementById(`${{prefix}}-kcal`);
        const p = document.getElementById(`${{prefix}}-protein`);
        const c = document.getElementById(`${{prefix}}-carbs`);
        const f = document.getElementById(`${{prefix}}-fat`);
        if (k) k.value = src && src.kcal !== undefined ? src.kcal : '';
        if (p) p.value = src && src.protein !== undefined ? src.protein : '';
        if (c) c.value = src && src.carbs !== undefined ? src.carbs : '';
        if (f) f.value = src && src.fat !== undefined ? src.fat : '';
      }};
      fill('goal-tr', tr);
      fill('goal-off', off);
    }}

    function populateGoalProfiles(profiles) {{
      if (!profiles) return;
      if (profiles.profiles) {{
        goalProfilesState = profiles;
        renderGoalProfileTabs();
        populateGoalForms();
        return;
      }}
      // Legacy fallback (training_default / day_off_default)
      const tr = profiles.training_default;
      if (tr) {{
        const k = document.getElementById('goal-tr-kcal');
        const p = document.getElementById('goal-tr-protein');
        const c = document.getElementById('goal-tr-carbs');
        const f = document.getElementById('goal-tr-fat');
        if (k && tr.kcal !== undefined) k.value = tr.kcal;
        if (p && tr.protein !== undefined) p.value = tr.protein;
        if (c && tr.carbs !== undefined) c.value = tr.carbs;
        if (f && tr.fat !== undefined) f.value = tr.fat;
      }}
      const off = profiles.day_off_default;
      if (off) {{
        const k = document.getElementById('goal-off-kcal');
        const p = document.getElementById('goal-off-protein');
        const c = document.getElementById('goal-off-carbs');
        const f = document.getElementById('goal-off-fat');
        if (k && off.kcal !== undefined) k.value = off.kcal;
        if (p && off.protein !== undefined) p.value = off.protein;
        if (c && off.carbs !== undefined) c.value = off.carbs;
        if (f && off.fat !== undefined) f.value = off.fat;
      }}
    }}

    async function saveGoalProfile(e, isDayOff) {{
      e.preventDefault();
      const prefix = isDayOff ? 'goal-off' : 'goal-tr';
      const payload = {{
        profile: currentGoalProfile,
        day_off: isDayOff,
        kcal: parseFloat(document.getElementById(`${{prefix}}-kcal`).value) || 0,
        protein: parseFloat(document.getElementById(`${{prefix}}-protein`).value) || 0,
        carbs: parseFloat(document.getElementById(`${{prefix}}-carbs`).value) || 0,
        fat: parseFloat(document.getElementById(`${{prefix}}-fat`).value) || 0
      }};
      try {{
        const res = await fetch('/api/set_goal_profile', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify(payload)
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          const label = GOAL_PROFILE_LABELS[currentGoalProfile] || currentGoalProfile;
          showToast(isDayOff ? `🏖️ Day Off de ${{label}} guardado.` : `🏋️ Entreno de ${{label}} guardado.`, 'ok');
          await fetchSummary();
        }} else {{
          showToast(data.message || 'Error al guardar objetivos', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión: ${{err.message}}`, 'error');
      }}
    }}

    async function activateGoalProfile() {{
      try {{
        const res = await fetch('/api/set_active_profile', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ profile: currentGoalProfile }})
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          const label = GOAL_PROFILE_LABELS[currentGoalProfile] || currentGoalProfile;
          showToast(`Perfil ${{label}} activado.`, 'ok');
          await fetchSummary();
        }} else {{
          showToast(data.message || 'Error al activar perfil', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión: ${{err.message}}`, 'error');
      }}
    }}

    async function toggleDayOffUI() {{
      const rawDate = document.getElementById('summary-date').value;
      const date = toBackendDate(rawDate) || toBackendDate(formatTodayIso(false));
      const targetState = !currentSummaryIsDayOff;
      try {{
        const res = await fetch('/api/toggle_day_off', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ date: date, is_day_off: targetState }})
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          showToast(data.is_day_off ? `🏖️ Day Off activado para ${{date}}` : `🏋️ Día de Entreno activado para ${{date}}`, 'ok');
          await fetchSummary();
        }} else if (data.code === 'not_found') {{
          toggleGoalProfilesPanel(true);
          showToast('Configura primero tus objetivos de Day Off en el panel superior.', 'info');
        }} else {{
          showToast(data.message || 'Error al cambiar modo Day Off', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión: ${{err.message}}`, 'error');
      }}
    }}

    function renderSummaryNutrition(data) {{
      const c = data.consumed || {{ kcal: 0, protein: 0, carbs: 0, fat: 0 }};
      const g = data.goal || {{ kcal: 0, protein: 0, carbs: 0, fat: 0 }};
      currentSummaryIsDayOff = !!g.is_day_off;
      const toggleBtn = document.getElementById('btn-toggle-day-off');
      if (toggleBtn) {{
        if (currentSummaryIsDayOff) {{
          toggleBtn.innerHTML = '🏖️ Day Off';
          toggleBtn.style.background = 'rgba(245, 158, 11, 0.2)';
          toggleBtn.style.borderColor = 'var(--warning)';
          toggleBtn.style.color = '#fcd34d';
        }} else {{
          toggleBtn.innerHTML = '🏋️ Día Entreno';
          toggleBtn.style.background = '';
          toggleBtn.style.borderColor = '';
          toggleBtn.style.color = '';
        }}
      }}
      const rem = data.remaining || {{
        kcal: Math.round(((g.kcal || 0) - c.kcal) * 10) / 10,
        protein: Math.round(((g.protein || 0) - c.protein) * 10) / 10,
        carbs: Math.round(((g.carbs || 0) - c.carbs) * 10) / 10,
        fat: Math.round(((g.fat || 0) - c.fat) * 10) / 10
      }};

      const formatCard = (title, consumed, goal, remaining, unit) => {{
        const hasGoal = goal && goal > 0;
        let remText = 'Sin meta';
        let badgeClass = 'badge-info';
        if (hasGoal) {{
          if (remaining >= 0) {{
            remText = `${{remaining}}${{unit}} restantes`;
            badgeClass = 'badge-ok';
          }} else {{
            remText = `${{Math.abs(remaining)}}${{unit}} excedidos ⚠️`;
            badgeClass = 'badge-danger';
          }}
        }}
        const goalLabel = hasGoal ? `Meta: ${{goal}}${{unit}}` : 'Sin meta fijada';
        return `
          <div class="macro-stat" style="background: var(--input-bg); border: 1px solid var(--border); border-radius: 6px; padding: 10px;">
            <div style="font-size: var(--fs-sm); color: var(--text-muted); text-transform: uppercase;">${{title}}</div>
            <div class="macro-val" style="margin: 4px 0;">${{consumed}}${{unit}}</div>
            <div style="font-size: var(--fs-sm); color: var(--text-muted);">${{goalLabel}}</div>
            <div style="margin-top: 6px;"><span class="badge ${{badgeClass}}">${{remText}}</span></div>
          </div>
        `;
      }};

      const container = document.getElementById('summary-macros');
      if (container) {{
        container.innerHTML = `
          ${{formatCard('Calorías', c.kcal, g.kcal, rem.kcal, ' kcal')}}
          ${{formatCard('Proteína', c.protein, g.protein, rem.protein, 'g')}}
          ${{formatCard('Carbohidratos', c.carbs, g.carbs, rem.carbs, 'g')}}
          ${{formatCard('Grasas', c.fat, g.fat, rem.fat, 'g')}}
        `;
      }}
    }}

    function renderSummaryHealth(healthData, date) {{
      const el = document.getElementById('summary-health');
      if (!el) return;
      const steps = healthData && healthData.steps;
      const sleep = healthData && healthData.sleep;
      const weight = healthData && healthData.weight;

      // 1. Steps (pulled exclusively from Google Health)
      let stepsContent = `
        <div style="color: var(--text-muted); font-size: var(--fs-md);">Sin registro</div>
        <div style="font-size: var(--fs-xs); color: var(--text-muted); margin-top: 4px;">Sincroniza con Google Health</div>
      `;
      if (steps) {{
        const distStr = steps.distance_km ? ` (${{steps.distance_km}} km)` : '';
        const sourceBadge = '<span style="font-size: var(--fs-xs); background: rgba(59, 130, 246, 0.2); color: #60a5fa; padding: 1px 5px; border-radius: 4px; margin-left: 4px;">Google Health</span>';
        stepsContent = `
          <div class="macro-val" style="color: var(--cyan);">${{Number(steps.steps).toLocaleString()}}</div>
          <div style="font-size: var(--fs-sm); color: var(--text-muted); margin-top: 2px;">pasos${{distStr}}${{sourceBadge}}</div>
        `;
      }}

      // 2. Sleep
      let sleepContent = `<div style="color: var(--text-muted); font-size: var(--fs-md);">Sin registro</div>`;
      if (sleep) {{
        sleepContent = `
          <div class="macro-val" style="color: #a78bfa;">${{sleep.duration_hours}}h</div>
          <div style="font-size: var(--fs-sm); color: var(--text-muted);">${{sleep.duration_minutes}} min totales</div>
          <div style="font-size: var(--fs-xs); color: var(--text-muted); margin-top: 4px;">P: ${{sleep.deep_sleep_minutes}}m | REM: ${{sleep.rem_sleep_minutes}}m | L: ${{sleep.light_sleep_minutes}}m</div>
        `;
      }}

      // 3. Weight
      let weightContent = `<div style="color: var(--text-muted); font-size: var(--fs-md);">Sin registro</div>`;
      if (weight) {{
        const bmiStr = weight.bmi ? ` | IMC: ${{weight.bmi}}` : '';
        const fatStr = weight.body_fat_pct ? ` | ${{weight.body_fat_pct}}% grasa` : '';
        weightContent = `
          <div class="macro-val" style="color: var(--warning);">${{weight.weight_kg}} kg</div>
          <div style="font-size: var(--fs-sm); color: var(--text-muted);">Peso corporal${{bmiStr}}${{fatStr}}</div>
        `;
      }}

      el.innerHTML = `
        <div class="macro-stat" style="background: var(--input-bg); border: 1px solid var(--border); border-radius: 6px; padding: 10px;">
          <div style="font-size: var(--fs-sm); color: var(--text-muted); text-transform: uppercase;">👟 Pasos</div>
          <div style="margin: 6px 0;">${{stepsContent}}</div>
        </div>
        <div class="macro-stat" style="background: var(--input-bg); border: 1px solid var(--border); border-radius: 6px; padding: 10px;">
          <div style="font-size: var(--fs-sm); color: var(--text-muted); text-transform: uppercase;">💤 Sueño</div>
          <div style="margin: 6px 0;">${{sleepContent}}</div>
        </div>
        <div class="macro-stat" style="background: var(--input-bg); border: 1px solid var(--border); border-radius: 6px; padding: 10px;">
          <div style="font-size: var(--fs-sm); color: var(--text-muted); text-transform: uppercase;">⚖️ Peso</div>
          <div style="margin: 6px 0;">${{weightContent}}</div>
        </div>
      `;
    }}

    const MEAL_TYPE_SECTIONS = [
      {{ key: 'desayuno', label: 'Desayuno', icon: '☕' }},
      {{ key: 'tentempie', label: 'Tentempié', icon: '🥪' }},
      {{ key: 'comida', label: 'Comida', icon: '🍲' }},
      {{ key: 'merienda', label: 'Merienda', icon: '🍎' }},
      {{ key: 'cena', label: 'Cena', icon: '🥗' }}
    ];

    function renderSummaryMeals(meals, spend) {{
      const container = document.getElementById('summary-meals-container');
      const emptyMsg = document.getElementById('summary-meals-empty');
      const spendBadge = document.getElementById('summary-spend-badge');
      if (spendBadge) {{
        spendBadge.textContent = `Gasto: ${{parseFloat(spend || 0).toFixed(2)}} €`;
      }}
      if (!container) return;
      container.innerHTML = '';

      const regularMeals = (meals || []).filter(m => !m.is_supplement);
      if (regularMeals.length === 0) {{
        if (emptyMsg) emptyMsg.style.display = 'block';
        return;
      }}
      if (emptyMsg) emptyMsg.style.display = 'none';

      MEAL_TYPE_SECTIONS.forEach(sec => {{
        const typeMeals = regularMeals.filter(m => {{
          const mt = (m.meal_type || (m.entry && m.entry.meal_type) || 'tentempie').toLowerCase();
          return mt === sec.key;
        }});

        if (typeMeals.length === 0) return;

        let totalKcal = 0;
        let totalP = 0;
        let totalC = 0;
        let totalF = 0;
        let totalSpend = 0;
        let rowsHtml = '';

        typeMeals.forEach(m => {{
          const entryId = m.entry ? m.entry.id : m.id;
          const name = m.name || (m.entry && (m.entry.item_name || m.entry.item_type)) || 'Alimento';
          const qty = m.quantity || (m.entry && m.entry.quantity) || 0;
          const unit = m.unit || (m.entry && m.entry.unit) || 'gr';
          const price = m.price ? `${{parseFloat(m.price).toFixed(2)}} €` : '-';
          const kcal = m.kcal || 0;
          const p = m.protein || 0;
          const c = m.carbs || 0;
          const f = m.fat || 0;

          totalKcal += kcal;
          totalP += p;
          totalC += c;
          totalF += f;
          if (m.price) totalSpend += parseFloat(m.price);

          const deleteBtn = entryId
            ? `<button type="button" class="btn btn-secondary btn-sm" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border-color: rgba(239, 68, 68, 0.3);" onclick="deleteMeal(${{entryId}}, '${{escapeHtml(name)}}')">🗑️ Eliminar</button>`
            : '-';

          rowsHtml += `
            <tr>
              <td><strong>${{escapeHtml(name)}}</strong></td>
              <td>${{qty}} ${{escapeHtml(unit)}}</td>
              <td>${{kcal}}</td>
              <td style="white-space: nowrap;">${{p}} / ${{c}} / ${{f}}g</td>
              <td>${{price}}</td>
              <td>${{deleteBtn}}</td>
            </tr>
          `;
        }});

        const spendStr = totalSpend > 0 ? ` • ${{totalSpend.toFixed(2)}} €` : '';
        const block = document.createElement('div');
        block.style.cssText = 'background: var(--input-bg); border: 1px solid var(--border); border-radius: 6px; padding: 12px; display: flex; flex-direction: column; gap: 8px;';
        block.innerHTML = `
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 6px;">
            <div style="font-weight: 700; color: var(--cyan); font-size: var(--fs-base);">${{sec.icon}} ${{sec.label}} <span style="font-size: var(--fs-sm); font-weight: normal; color: var(--text-muted);">(${{typeMeals.length}})</span></div>
            <div style="font-size: var(--fs-md); color: var(--text-muted); font-weight: 600;">
              <span style="color: var(--primary); font-weight: 700;">${{Math.round(totalKcal * 10) / 10}} kcal</span> • P: ${{Math.round(totalP * 10) / 10}}g | C: ${{Math.round(totalC * 10) / 10}}g | G: ${{Math.round(totalF * 10) / 10}}g${{spendStr}}
            </div>
          </div>
          <div class="table-container" style="margin-top: 4px;">
            <table>
              <thead>
                <tr>
                  <th>Alimento</th>
                  <th>Cantidad</th>
                  <th>Kcal</th>
                  <th>P / C / G</th>
                  <th>Precio</th>
                  <th>Acción</th>
                </tr>
              </thead>
              <tbody>
                ${{rowsHtml}}
              </tbody>
            </table>
          </div>
        `;
        container.appendChild(block);
      }});
    }}

    function renderSummaryWaterAndSupplements(waterAndSupplements, allMeals) {{
      const container = document.getElementById('summary-water-supplements-container');
      const badge = document.getElementById('summary-water-supplements-badge');
      if (!container) return;
      container.innerHTML = '';

      const supplements = (waterAndSupplements && waterAndSupplements.supplements)
        ? waterAndSupplements.supplements
        : (allMeals || []).filter(m => m.is_supplement);
      const creatine = (waterAndSupplements && waterAndSupplements.creatine)
        ? waterAndSupplements.creatine
        : null;

      let totalKcal = 0;
      let totalP = 0;
      let totalC = 0;
      let totalF = 0;
      let totalSpend = 1.25;

      let rowsHtml = `
        <tr>
          <td><strong>💧 Agua (Consumo diario)</strong></td>
          <td>3 L</td>
          <td>0</td>
          <td style="white-space: nowrap;">0 / 0 / 0g</td>
          <td>1.25 €</td>
          <td><span class="badge badge-info">Fijo diario</span></td>
        </tr>
      `;

      let dailyItemCount = 1;
      if (creatine && !creatine.already_logged) {{
        dailyItemCount += 1;
        const cEnabled = creatine.enabled !== false;
        const cPrice = Number(creatine.price || 0);
        const cKcal = Number(creatine.kcal || 0);
        const cP = Number(creatine.protein || 0);
        const cC = Number(creatine.carbs || 0);
        const cF = Number(creatine.fat || 0);
        if (cEnabled) {{
          totalKcal += cKcal;
          totalP += cP;
          totalC += cC;
          totalF += cF;
          totalSpend += cPrice;
        }}
        const cQtyLabel = creatine.unit === 'u' ? `${{creatine.quantity || 1}} u (5g)` : `${{creatine.quantity || 5}} ${{escapeHtml(creatine.unit || 'gr')}}`;
        const cRowStyle = cEnabled ? '' : 'opacity: 0.55;';
        rowsHtml += `
          <tr style="${{cRowStyle}}">
            <td><strong>💊 ${{escapeHtml(creatine.name || 'Creatina')}} (Diario)</strong></td>
            <td>${{cQtyLabel}}</td>
            <td>${{cKcal}}</td>
            <td style="white-space: nowrap;">${{cP}} / ${{cC}} / ${{cF}}g</td>
            <td>${{cEnabled ? `${{cPrice.toFixed(2)}} €` : '0.00 €'}}</td>
            <td>
              <label style="display: inline-flex; align-items: center; gap: 6px; cursor: pointer; font-size: var(--fs-md);">
                <input type="checkbox" id="toggle-daily-creatine" ${{cEnabled ? 'checked' : ''}} onchange="toggleDailyCreatineUI(this.checked)">
                <span>${{cEnabled ? 'Activa' : 'Omitida'}}</span>
              </label>
            </td>
          </tr>
        `;
      }}

      const dailySupplements = (waterAndSupplements && Array.isArray(waterAndSupplements.daily_supplements))
        ? waterAndSupplements.daily_supplements
        : [];
      dailySupplements.forEach(ds => {{
        if (ds.already_logged) return;
        dailyItemCount += 1;
        const dsEnabled = !!ds.enabled;
        const dsPrice = Number(ds.price || 0);
        const dsKcal = Number(ds.kcal || 0);
        const dsP = Number(ds.protein || 0);
        const dsC = Number(ds.carbs || 0);
        const dsF = Number(ds.fat || 0);
        if (dsEnabled) {{
          totalKcal += dsKcal;
          totalP += dsP;
          totalC += dsC;
          totalF += dsF;
          totalSpend += dsPrice;
        }}
        const dsStyle = dsEnabled ? '' : 'opacity: 0.55;';
        rowsHtml += `
          <tr style="${{dsStyle}}">
            <td><strong>💊 ${{escapeHtml(ds.name)}}</strong></td>
            <td>${{ds.quantity || 1}} ${{escapeHtml(ds.unit || 'u')}}</td>
            <td>${{dsKcal}}</td>
            <td style="white-space: nowrap;">${{dsP}} / ${{dsC}} / ${{dsF}}g</td>
            <td>${{dsEnabled ? `${{dsPrice.toFixed(2)}} €` : '0.00 €'}}</td>
            <td>
              <label style="display: inline-flex; align-items: center; gap: 6px; cursor: pointer; font-size: var(--fs-md);">
                <input type="checkbox" class="toggle-daily-supplement" data-ingredient-id="${{ds.ingredient_id}}" ${{dsEnabled ? 'checked' : ''}} onchange="toggleDailySupplementUI(${{ds.ingredient_id}}, this.checked)">
                <span>${{dsEnabled ? 'Activo' : 'Omitido'}}</span>
              </label>
            </td>
          </tr>
        `;
      }});

      supplements.forEach(m => {{
        const entryId = m.entry ? m.entry.id : m.id;
        const name = m.name || (m.entry && (m.entry.item_name || m.entry.item_type)) || 'Suplemento';
        const qty = m.quantity || (m.entry && m.entry.quantity) || 0;
        const unit = m.unit || (m.entry && m.entry.unit) || 'gr';
        const price = m.price ? `${{parseFloat(m.price).toFixed(2)}} €` : '-';
        const kcal = m.kcal || 0;
        const p = m.protein || 0;
        const c = m.carbs || 0;
        const f = m.fat || 0;

        totalKcal += kcal;
        totalP += p;
        totalC += c;
        totalF += f;
        if (m.price) totalSpend += parseFloat(m.price);

        const deleteBtn = entryId
          ? `<button type="button" class="btn btn-secondary btn-sm" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border-color: rgba(239, 68, 68, 0.3);" onclick="deleteMeal(${{entryId}}, '${{escapeHtml(name)}}')">🗑️ Eliminar</button>`
          : '-';

        rowsHtml += `
          <tr>
            <td><strong>💊 ${{escapeHtml(name)}}</strong></td>
            <td>${{qty}} ${{escapeHtml(unit)}}</td>
            <td>${{kcal}}</td>
            <td style="white-space: nowrap;">${{p}} / ${{c}} / ${{f}}g</td>
            <td>${{price}}</td>
            <td>${{deleteBtn}}</td>
          </tr>
        `;
      }});

      if (badge) {{
        badge.textContent = `Subtotal: ${{totalSpend.toFixed(2)}} €`;
      }}

      const block = document.createElement('div');
      block.style.cssText = 'background: var(--input-bg); border: 1px solid var(--border); border-radius: 6px; padding: 12px; display: flex; flex-direction: column; gap: 8px;';
      block.innerHTML = `
        <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 6px;">
          <div style="font-weight: 700; color: var(--cyan); font-size: var(--fs-base);">💧💊 Agua (3L) y Suplementos <span style="font-size: var(--fs-sm); font-weight: normal; color: var(--text-muted);">(${{dailyItemCount + supplements.length}})</span></div>
          <div style="font-size: var(--fs-md); color: var(--text-muted); font-weight: 600;">
            <span style="color: var(--primary); font-weight: 700;">${{Math.round(totalKcal * 10) / 10}} kcal</span> • P: ${{Math.round(totalP * 10) / 10}}g | C: ${{Math.round(totalC * 10) / 10}}g | G: ${{Math.round(totalF * 10) / 10}}g • ${{totalSpend.toFixed(2)}} €
          </div>
        </div>
        <div class="table-container" style="margin-top: 4px;">
          <table>
            <thead>
              <tr>
                <th>Elemento</th>
                <th>Cantidad</th>
                <th>Kcal</th>
                <th>P / C / G</th>
                <th>Precio</th>
                <th>Acción</th>
              </tr>
            </thead>
            <tbody>
              ${{rowsHtml}}
            </tbody>
          </table>
        </div>
      `;
      container.appendChild(block);
    }}

    async function toggleDailyCreatineUI(enabled) {{
      const rawDate = document.getElementById('summary-date')?.value;
      const date = toBackendDate(rawDate) || toBackendDate(formatTodayIso(false));
      try {{
        const res = await fetch('/api/toggle_daily_creatine', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ date, enabled: !!enabled }})
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          showToast(enabled ? 'Creatina diaria activada' : 'Creatina diaria desactivada', 'ok');
          await fetchSummary();
        }} else {{
          showToast(data.message || 'Error al actualizar creatina diaria', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión: ${{err.message}}`, 'error');
      }}
    }}

    async function toggleDailySupplementUI(ingredientId, enabled) {{
      const rawDate = document.getElementById('summary-date')?.value;
      const date = toBackendDate(rawDate) || toBackendDate(formatTodayIso(false));
      try {{
        const res = await fetch('/api/toggle_daily_supplement', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ ingredient_id: ingredientId, date, enabled: !!enabled }})
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          showToast(enabled ? 'Suplemento activado' : 'Suplemento omitido', 'ok');
          await fetchSummary();
        }} else {{
          showToast(data.message || 'Error al actualizar suplemento', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión: ${{err.message}}`, 'error');
      }}
    }}

    async function deleteMeal(entryId, name) {{
      if (!confirm(`¿Seguro que deseas eliminar la comida "${{name}}"?`)) return;
      try {{
        const res = await fetch('/api/delete_meal', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ entry_id: entryId, async_sync: true }})
        }});
        const data = await res.json();
        if (data.status === 'ok') {{
          showToast(`Comida "${{name}}" eliminada correctamente.`, 'ok');
          await fetchSummary();
        }} else {{
          showToast(data.message || 'Error al eliminar la comida', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión al eliminar comida: ${{err.message}}`, 'error');
      }}
    }}

    function renderSummaryWorkouts(sessions) {{
      const container = document.getElementById('summary-workouts-container');
      const emptyMsg = document.getElementById('summary-workouts-empty');
      if (!container) return;
      container.innerHTML = '';
      if (!sessions || sessions.length === 0) {{
        if (emptyMsg) emptyMsg.style.display = 'block';
        return;
      }}
      if (emptyMsg) emptyMsg.style.display = 'none';
      sessions.forEach((s, idx) => {{
        const div = document.createElement('div');
        div.style.cssText = 'background: var(--input-bg); border: 1px solid var(--border); border-radius: 6px; padding: 12px; display: flex; flex-direction: column; gap: 8px;';
        
        let setsRows = '';
        const exerciseBest1RM = {{}};
        (s.sets || []).forEach(set => {{
          const hasWeightReps = set.weight !== null && set.weight !== undefined && set.reps !== null && set.reps !== undefined;
          let e1rmVal = null;
          if (set.estimated_1rm !== null && set.estimated_1rm !== undefined) {{
            e1rmVal = Number(set.estimated_1rm);
          }} else if (hasWeightReps && Number(set.weight) > 0 && Number(set.reps) > 0) {{
            const w = Number(set.weight);
            const r = Number(set.reps);
            e1rmVal = r === 1 ? w : Math.round(w * (1 + r / 30) * 10) / 10;
          }}

          if (e1rmVal !== null && set.exercise) {{
            if (!exerciseBest1RM[set.exercise] || e1rmVal > exerciseBest1RM[set.exercise]) {{
              exerciseBest1RM[set.exercise] = e1rmVal;
            }}
          }}

          const e1rmStr = e1rmVal !== null ? `${{e1rmVal}} kg` : '-';
          if (set.duration !== null && set.duration !== undefined && !hasWeightReps) {{
            const durMin = Math.round((Number(set.duration) / 60) * 10) / 10;
            setsRows += `
              <tr>
                <td><strong>${{escapeHtml(set.exercise)}}</strong></td>
                <td>Serie ${{set.set_number}}</td>
                <td>${{durMin}} min</td>
                <td><span class="badge" style="background: #1e3a8a; color: #93c5fd;">⏱️ Tiempo</span></td>
                <td><span style="color: var(--text-muted);">-</span></td>
              </tr>
            `;
          }} else if (set.distance !== null && set.distance !== undefined && !hasWeightReps) {{
            setsRows += `
              <tr>
                <td><strong>${{escapeHtml(set.exercise)}}</strong></td>
                <td>Serie ${{set.set_number}}</td>
                <td>${{set.distance}} m</td>
                <td><span class="badge" style="background: #4c1d95; color: #c4b5fd;">📏 Distancia</span></td>
                <td><span style="color: var(--text-muted);">-</span></td>
              </tr>
            `;
          }} else {{
            setsRows += `
              <tr>
                <td><strong>${{escapeHtml(set.exercise)}}</strong></td>
                <td>Serie ${{set.set_number}}</td>
                <td>${{set.weight ?? 0}} kg</td>
                <td>${{set.reps ?? '-'}}</td>
                <td><span style="color: var(--primary); font-weight: 700;">${{e1rmStr}}</span></td>
              </tr>
            `;
          }}
        }});

        const ex1rmEntries = Object.entries(exerciseBest1RM);
        const ex1rmBadgesHtml = ex1rmEntries.length > 0
          ? `<div class="summary-exercise-1rm-badges" style="display: flex; flex-wrap: wrap; gap: 6px;">` +
            ex1rmEntries.map(([exName, best1rm]) =>
              `<span class="badge badge-ok">🏆 ${{escapeHtml(exName)}}: 1RM Est. ${{best1rm}} kg</span>`
            ).join('') +
            `</div>`
          : '';

        const notesStr = s.notes ? `<div style="font-size: var(--fs-md); color: var(--text-muted);">${{escapeHtml(s.notes)}}</div>` : '';
        div.innerHTML = `
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border); padding-bottom: 6px;">
            <div style="font-weight: 700; color: var(--cyan);">🏋️ Sesión #${{idx + 1}} — ${{s.date || ''}}</div>
            <span class="badge badge-info">${{s.sets ? s.sets.length : 0}} series</span>
          </div>
          ${{notesStr}}
          ${{ex1rmBadgesHtml}}
          <div class="table-container" style="margin-top: 4px;">
            <table>
              <thead>
                <tr>
                  <th>Ejercicio</th>
                  <th>Serie</th>
                  <th>Peso / Duración</th>
                  <th>Reps</th>
                  <th>1RM Est.</th>
                </tr>
              </thead>
              <tbody>
                ${{setsRows}}
              </tbody>
            </table>
          </div>
        `;
        container.appendChild(div);
      }});
    }}

    // BODY PROGRESS TRACKING
    const PROGRESS_METRICS = {{
      weight_kg: {{ label: 'Peso', unit: 'kg', color: '#10b981' }},
      waist_cm: {{ label: 'Cintura', unit: 'cm', color: '#06b6d4' }},
      chest_cm: {{ label: 'Pecho', unit: 'cm', color: '#38bdf8' }},
      arm_cm: {{ label: 'Brazo', unit: 'cm', color: '#f59e0b' }},
      leg_cm: {{ label: 'Pierna', unit: 'cm', color: '#a78bfa' }}
    }};
    let bodyProgressEntries = [];
    let activeProgressMetric = 'weight_kg';
    let selectedProgressDate = null;

    function toIsoDateFromBackend(ddmmyyyy) {{
      if (!ddmmyyyy || !/^\\d{{2}}-\\d{{2}}-\\d{{4}}$/.test(ddmmyyyy)) return '';
      const [d, m, y] = ddmmyyyy.split('-');
      return `${{y}}-${{m}}-${{d}}`;
    }}

    function shiftProgressMonth(delta) {{
      const monthInput = document.getElementById('progress-month');
      if (!monthInput) return;
      const val = monthInput.value || formatTodayIso(false).slice(0, 7);
      const [yStr, mStr] = val.split('-');
      const dt = new Date(Number(yStr), Number(mStr) - 1 + delta, 1);
      const pad = n => String(n).padStart(2, '0');
      monthInput.value = `${{dt.getFullYear()}}-${{pad(dt.getMonth() + 1)}}`;
      selectedProgressDate = null;
      fetchBodyProgress();
    }}

    function setProgressMetric(metricKey) {{
      if (!PROGRESS_METRICS[metricKey]) return;
      activeProgressMetric = metricKey;
      document.querySelectorAll('#progress-metric-pills .progress-pill').forEach(btn => {{
        btn.classList.toggle('active', btn.dataset.metric === metricKey);
      }});
      renderProgressChart();
    }}

    function resetBodyProgressForm() {{
      const form = document.getElementById('form-body-progress');
      if (form) form.reset();
      const dateEl = document.getElementById('progress-date');
      if (dateEl) dateEl.value = formatTodayIso(false);
    }}

    function parseOptionalMetric(id) {{
      const el = document.getElementById(id);
      if (!el || el.value === '' || el.value === null) return null;
      const n = parseFloat(el.value);
      return Number.isFinite(n) ? n : null;
    }}

    async function submitBodyProgress(e) {{
      e.preventDefault();
      const rawDate = document.getElementById('progress-date')?.value;
      const formattedDate = toBackendDate(rawDate) || toBackendDate(formatTodayIso(false));
      const payload = {{
        date: formattedDate,
        weight_kg: parseOptionalMetric('progress-weight'),
        waist_cm: parseOptionalMetric('progress-waist'),
        chest_cm: parseOptionalMetric('progress-chest'),
        arm_cm: parseOptionalMetric('progress-arm'),
        leg_cm: parseOptionalMetric('progress-leg'),
        notes: (document.getElementById('progress-notes')?.value || '').trim() || null
      }};
      const hasAny = [payload.weight_kg, payload.waist_cm, payload.chest_cm, payload.arm_cm, payload.leg_cm].some(v => v !== null);
      if (!hasAny) {{
        showToast('Introduce al menos una medición (Peso, Cintura, Pecho, Brazo o Pierna).', 'error');
        return;
      }}
      const prompt = `Registra progreso corporal del ${{formattedDate}}`;
      const res = await executeAction('log_body_progress', payload, 'progress-result', prompt);
      if (res && res.status === 'ok') {{
        const monthInput = document.getElementById('progress-month');
        if (monthInput && rawDate && rawDate.length >= 7) {{
          monthInput.value = rawDate.slice(0, 7);
        }}
        await fetchBodyProgress(formattedDate);
      }}
    }}

    async function fetchBodyProgress(preferredDate = null) {{
      const monthInput = document.getElementById('progress-month');
      const month = (monthInput && monthInput.value) ? monthInput.value : formatTodayIso(false).slice(0, 7);
      try {{
        const resp = await fetch(`/api/list_body_progress?month=${{encodeURIComponent(month)}}`);
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();
        if (data.status === 'ok') {{
          bodyProgressEntries = data.entries || [];
          if (preferredDate && bodyProgressEntries.some(e => e.date === preferredDate)) {{
            selectedProgressDate = preferredDate;
          }} else if (selectedProgressDate && bodyProgressEntries.some(e => e.date === selectedProgressDate)) {{
            // keep current selection
          }} else if (bodyProgressEntries.length > 0) {{
            selectedProgressDate = bodyProgressEntries[bodyProgressEntries.length - 1].date;
          }} else {{
            selectedProgressDate = null;
          }}
          renderProgressChart();
          renderProgressDayDetail();
        }}
      }} catch (err) {{
        const wrap = document.getElementById('progress-chart-svg-wrap');
        if (wrap) wrap.innerHTML = `<div style="color: var(--text-muted); text-align: center; padding: 16px;">No se pudo cargar el progreso (${{escapeHtml(err.message)}}).</div>`;
      }}
    }}

    function selectProgressDay(dateStr) {{
      selectedProgressDate = dateStr;
      renderProgressChart();
      renderProgressDayDetail();
    }}

    function editBodyProgressDay(dateStr) {{
      const entry = bodyProgressEntries.find(e => e.date === dateStr);
      if (!entry) return;
      document.getElementById('progress-date').value = toIsoDateFromBackend(entry.date);
      document.getElementById('progress-weight').value = entry.weight_kg ?? '';
      document.getElementById('progress-waist').value = entry.waist_cm ?? '';
      document.getElementById('progress-chest').value = entry.chest_cm ?? '';
      document.getElementById('progress-arm').value = entry.arm_cm ?? '';
      document.getElementById('progress-leg').value = entry.leg_cm ?? '';
      document.getElementById('progress-notes').value = entry.notes || '';
      document.getElementById('form-body-progress').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
    }}

    async function deleteBodyProgressEntry(progressId, dateStr) {{
      if (!confirm(`¿Seguro que deseas eliminar el registro de progreso del ${{dateStr}}?`)) return;
      try {{
        const resp = await fetch('/api/delete_body_progress', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ progress_id: progressId }})
        }});
        const data = await resp.json();
        if (data.status === 'ok') {{
          showToast(`Registro del ${{dateStr}} eliminado.`, 'ok');
          if (selectedProgressDate === dateStr) selectedProgressDate = null;
          await fetchBodyProgress();
        }} else {{
          showToast(data.message || 'Error al eliminar el registro', 'error');
        }}
      }} catch (err) {{
        showToast(`Error de conexión: ${{err.message}}`, 'error');
      }}
    }}

    function renderProgressChart() {{
      const wrap = document.getElementById('progress-chart-svg-wrap');
      const emptyEl = document.getElementById('progress-chart-empty');
      const hintEl = document.getElementById('progress-chart-hint');
      if (!wrap) return;

      if (!bodyProgressEntries || bodyProgressEntries.length === 0) {{
        wrap.innerHTML = '';
        if (emptyEl) emptyEl.style.display = 'block';
        if (hintEl) hintEl.style.display = 'none';
        return;
      }}
      if (emptyEl) emptyEl.style.display = 'none';
      if (hintEl) hintEl.style.display = 'block';

      const monthVal = document.getElementById('progress-month')?.value || formatTodayIso(false).slice(0, 7);
      const [yearNum, monthNum] = monthVal.split('-').map(Number);
      const daysInMonth = new Date(yearNum, monthNum, 0).getDate();
      const meta = PROGRESS_METRICS[activeProgressMetric] || PROGRESS_METRICS.weight_kg;

      const W = 720, H = 250;
      const padL = 56, padR = 24, padT = 24, padB = 34;
      const plotW = W - padL - padR;
      const plotH = H - padT - padB;

      const dayX = day => padL + (daysInMonth > 1 ? ((day - 1) / (daysInMonth - 1)) * plotW : plotW / 2);

      const metricValues = bodyProgressEntries
        .map(e => e[activeProgressMetric])
        .filter(v => v !== null && v !== undefined && Number.isFinite(Number(v)))
        .map(Number);

      let yMin = 0, yMax = 100;
      if (metricValues.length === 1) {{
        const v = metricValues[0];
        const span = Math.max(2, Math.round(v * 0.05 * 10) / 10);
        yMin = Math.max(0, v - span);
        yMax = v + span;
      }} else if (metricValues.length > 1) {{
        const lo = Math.min(...metricValues);
        const hi = Math.max(...metricValues);
        const pad = hi === lo ? Math.max(2, lo * 0.05) : (hi - lo) * 0.18;
        yMin = Math.max(0, lo - pad);
        yMax = hi + pad;
      }}
      const valY = v => padT + plotH - ((v - yMin) / (yMax - yMin || 1)) * plotH;

      // Horizontal grid lines & Y labels
      let gridHtml = '';
      const ySteps = 4;
      for (let i = 0; i <= ySteps; i++) {{
        const frac = i / ySteps;
        const y = padT + plotH - frac * plotH;
        const labelVal = Math.round((yMin + frac * (yMax - yMin)) * 10) / 10;
        gridHtml += `<line x1="${{padL}}" y1="${{y}}" x2="${{W - padR}}" y2="${{y}}" stroke="#334155" stroke-dasharray="3 4" stroke-width="1" />`;
        gridHtml += `<text x="${{padL - 8}}" y="${{y + 4}}" text-anchor="end" fill="#94a3b8" font-size="12">${{labelVal}}</text>`;
      }}

      // X-axis day ticks (1, 5, 10, 15, 20, 25, daysInMonth)
      const ticks = [1, 5, 10, 15, 20, 25, daysInMonth].filter((d, idx, arr) => d <= daysInMonth && arr.indexOf(d) === idx);
      let xAxisHtml = `<line x1="${{padL}}" y1="${{padT + plotH}}" x2="${{W - padR}}" y2="${{padT + plotH}}" stroke="#475569" stroke-width="1" />`;
      ticks.forEach(d => {{
        const x = dayX(d);
        xAxisHtml += `<text x="${{x}}" y="${{H - 10}}" text-anchor="middle" fill="#94a3b8" font-size="12">${{d}}</text>`;
      }});

      // Polyline for entries that have the active metric
      const plotted = bodyProgressEntries
        .map(e => {{
          const day = parseInt(e.date.split('-')[0], 10);
          const rawVal = e[activeProgressMetric];
          const hasMetric = rawVal !== null && rawVal !== undefined;
          return {{
            entry: e,
            day,
            x: dayX(day),
            y: hasMetric ? valY(Number(rawVal)) : (padT + plotH - 10),
            val: hasMetric ? Number(rawVal) : null,
            hasMetric
          }};
        }});

      const linePts = plotted.filter(p => p.hasMetric);
      let lineHtml = '';
      if (linePts.length >= 2) {{
        const ptsAttr = linePts.map(p => `${{p.x.toFixed(1)}},${{p.y.toFixed(1)}}`).join(' ');
        lineHtml = `<polyline fill="none" stroke="${{meta.color}}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" points="${{ptsAttr}}" />`;
      }}

      // Clickable points for every logged day in the month
      let pointsHtml = '';
      plotted.forEach(p => {{
        const isSelected = p.entry.date === selectedProgressDate;
        const fill = p.hasMetric ? meta.color : '#1e293b';
        const stroke = isSelected ? '#f8fafc' : meta.color;
        const titleText = p.hasMetric
          ? `${{p.entry.date}}: ${{p.val}} ${{meta.unit}}`
          : `${{p.entry.date}} (sin ${{meta.label.toLowerCase()}})`;
        const halo = isSelected
          ? `<circle cx="${{p.x.toFixed(1)}}" cy="${{p.y.toFixed(1)}}" r="11" fill="${{meta.color}}" fill-opacity="0.25" />`
          : '';
        const selectedLbl = (isSelected && p.hasMetric)
          ? `<text x="${{p.x.toFixed(1)}}" y="${{(p.y - 13).toFixed(1)}}" text-anchor="middle" fill="#f8fafc" font-size="12" font-weight="700">${{p.val}} ${{meta.unit}}</text>`
          : '';
        pointsHtml += `
          <g class="progress-point-hit" data-date="${{escapeHtml(p.entry.date)}}" onclick="selectProgressDay('${{escapeHtml(p.entry.date)}}')">
            <title>${{escapeHtml(titleText)}}</title>
            ${{halo}}
            <circle cx="${{p.x.toFixed(1)}}" cy="${{p.y.toFixed(1)}}" r="${{isSelected ? 7 : 5.5}}" fill="${{fill}}" stroke="${{stroke}}" stroke-width="${{isSelected ? 2.5 : 2}}" />
            <circle cx="${{p.x.toFixed(1)}}" cy="${{p.y.toFixed(1)}}" r="16" fill="transparent" />
            ${{selectedLbl}}
          </g>
        `;
      }});

      wrap.innerHTML = `
        <svg class="progress-svg" viewBox="0 0 ${{W}} ${{H}}" role="img" aria-label="Gráfica mensual de ${{escapeHtml(meta.label)}}">
          <text x="${{padL}}" y="14" fill="#94a3b8" font-size="12" font-weight="600">${{escapeHtml(meta.label)}} (${{escapeHtml(meta.unit)}})</text>
          ${{gridHtml}}
          ${{xAxisHtml}}
          ${{lineHtml}}
          ${{pointsHtml}}
        </svg>
      `;
    }}

    function renderProgressDayDetail() {{
      const el = document.getElementById('progress-day-detail');
      if (!el) return;
      const entry = bodyProgressEntries.find(e => e.date === selectedProgressDate);
      if (!entry) {{
        el.style.display = 'none';
        el.innerHTML = '';
        return;
      }}
      const fmt = (val, unit) => (val !== null && val !== undefined) ? `${{val}} ${{unit}}` : '-';
      const notesHtml = entry.notes
        ? `<div style="font-size: var(--fs-md); color: var(--text-muted); border-top: 1px solid var(--border); padding-top: 8px;">📝 ${{escapeHtml(entry.notes)}}</div>`
        : '';
      el.innerHTML = `
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
          <div style="font-weight: 700; color: var(--cyan); font-size: var(--fs-lg);">📍 Mediciones del ${{escapeHtml(entry.date)}}</div>
          <div style="display: flex; gap: 6px;">
            <button type="button" class="btn btn-secondary btn-sm" onclick="editBodyProgressDay('${{escapeHtml(entry.date)}}')">✏️ Editar</button>
            <button type="button" class="btn btn-secondary btn-sm" style="background: rgba(239, 68, 68, 0.15); color: #f87171; border-color: rgba(239, 68, 68, 0.3);" onclick="deleteBodyProgressEntry(${{entry.id}}, '${{escapeHtml(entry.date)}}')">🗑️ Eliminar</button>
          </div>
        </div>
        <div class="progress-detail-grid">
          <div class="progress-detail-card">
            <div style="font-size: var(--fs-xs); color: var(--text-muted); text-transform: uppercase;">Peso</div>
            <div class="macro-val" style="color: #10b981; margin-top: 4px;">${{fmt(entry.weight_kg, 'kg')}}</div>
          </div>
          <div class="progress-detail-card">
            <div style="font-size: var(--fs-xs); color: var(--text-muted); text-transform: uppercase;">Cintura</div>
            <div class="macro-val" style="color: #06b6d4; margin-top: 4px;">${{fmt(entry.waist_cm, 'cm')}}</div>
          </div>
          <div class="progress-detail-card">
            <div style="font-size: var(--fs-xs); color: var(--text-muted); text-transform: uppercase;">Pecho</div>
            <div class="macro-val" style="color: #38bdf8; margin-top: 4px;">${{fmt(entry.chest_cm, 'cm')}}</div>
          </div>
          <div class="progress-detail-card">
            <div style="font-size: var(--fs-xs); color: var(--text-muted); text-transform: uppercase;">Brazo</div>
            <div class="macro-val" style="color: #f59e0b; margin-top: 4px;">${{fmt(entry.arm_cm, 'cm')}}</div>
          </div>
          <div class="progress-detail-card">
            <div style="font-size: var(--fs-xs); color: var(--text-muted); text-transform: uppercase;">Pierna</div>
            <div class="macro-val" style="color: #a78bfa; margin-top: 4px;">${{fmt(entry.leg_cm, 'cm')}}</div>
          </div>
        </div>
        ${{notesHtml}}
      `;
      el.style.display = 'flex';
    }}

    // Initial fetch of catalogs and summary
    fetchIngredientsList();
    fetchRecipesList();
    fetchExercisesList();
    loadWorkoutForSelectedDate();
    fetchBodyProgress();
    fetchSummary();

    if ('serviceWorker' in navigator) {{
      navigator.serviceWorker.register('/sw.js').catch(() => {{}});
    }}
  </script>
</body>
</html>
"""
