from math import atan, pi, atan, hypot

def to_dms(angle, c):
	if angle < 0:
		angle = -1 * angle

	whole = 0
	decimal = 0
	dms = [0, 0, 0]

	for i in range(3):
		whole = int(angle)
		decimal = angle - whole

		if whole < 10:
			dms[i] = "0" + str(whole)
		else:
			dms[i] = whole

		angle = decimal * 60

	if c == 3:	
		return str(dms[0]) + "°" + str(dms[1]) + "'" + str(dms[2]) + '"'

	elif c == 2:
		return str(dms[0]) + "°" + str(dms[1]) + "'" 
	
	elif c == 1:
		return str(dms[0]) + "°"

	else:
		return None		

def bearing_and_distance(point_1, point_2):
	delta_x = point_2[1] - point_1[1]
	delta_y = point_2[2] - point_1[2]
	distance = round(hypot(delta_x, delta_y), 2)
	bearing = "No definido"
 
	if delta_x > 0 and delta_y > 0:
		bearing = "N {} E".format(to_dms(atan(delta_x/delta_y)*(180/pi), 2))

	elif delta_x > 0 and delta_y < 0:
		bearing = "S {} E".format(to_dms(atan(delta_x/delta_y)*(180/pi), 2))

	elif delta_y < 0 and delta_y < 0:
		bearing = "S {} W".format(to_dms(atan(delta_x/delta_y)*(180/pi), 2))	

	elif delta_x < 0 and delta_y > 0:
		bearing = "N {} W".format(to_dms(atan(delta_x/delta_y)*(180/pi), 2))

	elif delta_x > 0 and delta_y == 0:
		bearing = "N 90°00' E"
	
	elif delta_x == 0 and delta_y < 0:
		bearing = "S 00°00' E"

	elif delta_x < 0 and delta_y == 0:
		bearing = "N 90°00' W"
	
	elif delta_x == 0 and delta_y > 0:
		bearing = "N 00°00' E"
  
	return (bearing, round(distance, 2))