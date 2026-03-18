from predict_match import predict

team1 = input("Enter Team 1: ")
team2 = input("Enter Team 2: ")

winner = predict(team1,team2)

print("Predicted Winner:",winner)