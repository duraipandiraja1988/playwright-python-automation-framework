Feature: Shopping cart
  As a logged-in user
  I want to add products to the cart
  So that I can purchase them later

  Background:
    Given I am logged in with valid credentials

  @smoke
  Scenario: Add a product to the cart
    When I add "Sauce Labs Backpack" to the cart
    Then the cart badge should show "1"

  @regression
  Scenario: Remove a product from the cart
    Given I have added "Sauce Labs Backpack" to the cart
    When I remove "Sauce Labs Backpack" from the cart
    Then the cart badge should not be visible
