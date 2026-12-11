
# Probability of Selecting Two White Balls

# Number of balls
red_balls = 1
blue_balls = 6
white_balls = 3

# Calculate total number of balls
total_balls = red_balls + blue_balls + white_balls

# Probability of getting a white ball
probability_first_white = white_balls / total_balls

# Since the first ball is replaced,
# the probability of getting a white ball again remains the same
probability_second_white = white_balls / total_balls

# Calculate probability of both balls being white
total_probability = probability_first_white * probability_second_white

# Display the results
print("Total number of balls:", total_balls)
print("Probability of first ball being white:", probability_first_white)
print("Probability of second ball being white:", probability_second_white)

print("Probability of getting two white balls:", total_probability)

print("Winning probability:", total_probability * 100, "%")
