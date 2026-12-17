@selenium @carrito
Feature: Agregar producto al carrito (Selenium)

  Scenario: Agregar un producto al carrito de un usuario autenticado
    Given el usuario ha iniciado sesión
    When agrega el producto "Samsung galaxy s6" al carrito
    Then el carrito contiene el producto "Samsung galaxy s6"
