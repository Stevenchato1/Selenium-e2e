@selenium @login
Feature: Login de usuario en Demoblaze (Selenium)

  @smoke
  Scenario: Login exitoso muestra el usuario en la barra de navegación
    Given el usuario se encuentra en la página principal
    When inicia sesión con credenciales válidas
    Then la barra de navegación muestra el mensaje de bienvenida con su usuario
