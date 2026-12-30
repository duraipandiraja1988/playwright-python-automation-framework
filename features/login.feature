Feature: Login functionality
  As a registered user
  I want to log in to the application
  So that I can access the products page

  Background:
    Given I am on the login page

  @smoke
  Scenario: Successful login with valid credentials
    When I enter valid username and password
    And I click the login button
    Then I should see the products page

  @regression
  Scenario: Login fails with invalid credentials
    When I enter username "invalid_user" and password "wrong_password"
    And I click the login button
    Then I should see an error message

  @regression
  Scenario Outline: Login fails for locked and invalid users
    When I enter username "<username>" and password "<password>"
    And I click the login button
    Then I should see an error message

    Examples:
      | username        | password     |
      | locked_out_user | secret_sauce |
      | invalid_user    | secret_sauce |
      | standard_user   | wrong_pass   |
