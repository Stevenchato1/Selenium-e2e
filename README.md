# Demoblaze E2E – Selenium + behave (Reto 4)

Proyecto independiente con **Selenium 4.55.0**, **behave 1.3.3** (Gherkin) y Page Object Model.

Escenarios (`features/`):
- `selenium_login.feature`: login exitoso muestra el usuario en la barra de navegación.
- `selenium_carrito.feature`: agregar un producto al carrito de un usuario autenticado.

Evidencias: `reports/junit/*.xml` y `reports/screenshots/selenium/` ante fallos.

## Estructura
```
selenium-e2e/
├── behave.ini · config.py · requirements.txt · Jenkinsfile
├── features/   (environment.py, steps/common_steps.py, 2 .feature)
└── pages/selenium_pages/   (base_page, home_page, product_page, cart_page, app)
```

## Ejecución local (VS Code)
1. `code selenium-e2e`
2. Terminal:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1        # Windows; en Linux/macOS: source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Variables con una cuenta creada previamente en Demoblaze (*Sign up*). Los valores de abajo son de ejemplo y no existen: con ellos el login falla con "User does not exist.".
   ```powershell
   $env:DEMOBLAZE_USER="usuario_test"; $env:DEMOBLAZE_PASSWORD="password_test"; $env:HEADLESS="false"
   ```
4. `behave` (o `behave --tags=login` / `behave --tags=carrito`).

## CI con Jenkins
1. Agente con Python 3.10+ (`python3-venv`), Google Chrome e internet (Selenium Manager descarga el chromedriver).
2. Plugins: Pipeline, Git, JUnit, Credentials Binding.
3. Credencial tipo *Username with password*, ID `demoblaze-test-account`.
4. Repositorio:
   ```bash
   git init && git add . && git commit -m "feat: Selenium E2E Demoblaze"
   git branch -M main && git remote add origin <URL> && git push -u origin main
   ```
5. Job: *New Item → Pipeline → Pipeline script from SCM*, Git, branch `main`, Script Path `Jenkinsfile`.
6. *Build Now*: stages `Setup` y `E2E Selenium`; resultados en *Test Result*, screenshots en *Artifacts*.

## Riesgos y supuestos
- Ejecutado en local contra demoblaze.com (Chrome headless): 2 escenarios y 6 steps pasan, estable en ejecuciones repetidas.
- Tras un login correcto Demoblaze recarga la página; `login()` espera a que aparezca "Welcome <usuario>" antes de seguir. Si las credenciales no son válidas, el test falla con el texto del alert (p. ej. `Login rejected by Demoblaze: User does not exist.`).
- Se asume que agregar al carrito requiere sesión; por eso el escenario hace login primero.
- La cuenta de prueba debe existir; el proyecto no crea usuarios.
