# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from typing import Any
class LeaderboardTypes:
	"""
	leaderboard types

	attributes:
	
	- Day
	- Week
	- Reputation
	- Check
	- Quiz

	- all (list of all attributes)

	"""
	
	Day: int = 1
	Week: int = 2
	Reputation: int = 3
	Check: int = 4
	Quiz: int = 5
	
	all: tuple[Any, ...] = (Day, Week, Reputation, Check, Quiz)
