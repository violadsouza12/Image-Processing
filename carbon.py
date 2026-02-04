import cv2
import math



points = []

def click_event(event, x, y, flags, param):
    global points
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        cv2.circle(img, (x, y), 1, (0, 0, 255), -1)
        cv2.imshow('image', img)
        print(f"Point {len(points)}: {x}, {y}")


img_path = r'C:\\Users\\SHASHIDHAR\\Downloads\\opencv\\tree_person_highlighted.jpg'
img = cv2.imread(img_path)
cv2.imshow('image', img)
cv2.setMouseCallback('image', click_event)

print("Instructions:")
print("1. Click bottom of the person")
print("2. Click top of the person")
print("3. Click bottom of the tree")
print("4. Click top of the tree")
print("5. Click left edge of the trunk")
print("6. Click right edge of the trunk")

cv2.waitKey(0)
cv2.destroyAllWindows()

if len(points) != 6:
    print("Error: You must click exactly 6 points!")
    exit()


person_bottom, person_top, tree_bottom, tree_top, trunk_left, trunk_right = points


person_height_m = float(input("Enter actual height of person (m): "))


person_px_height = abs(person_bottom[1] - person_top[1])
scale = person_height_m / person_px_height  


tree_px_height = abs(tree_bottom[1] - tree_top[1])
tree_height_m = tree_px_height * scale


trunk_px_diameter = abs(trunk_right[0] - trunk_left[0])
trunk_diameter_m = trunk_px_diameter * scale


trunk_radius_m = trunk_diameter_m / 2
trunk_volume_m3 = math.pi * trunk_radius_m**2 * tree_height_m


wood_density = 600  
AGB_kg = trunk_volume_m3 * wood_density


carbon_kg = AGB_kg * 0.5


average_growth_m_per_year = 0.5  
tree_age_years = tree_height_m / average_growth_m_per_year


print("\n--- Tree Measurements & Carbon Estimate ---")
print(f"Tree Height: {tree_height_m:.2f} m")
print(f"Trunk Diameter: {trunk_diameter_m:.2f} m")
print(f"Trunk Volume: {trunk_volume_m3:.2f} m³")
print(f"Above-Ground Biomass (AGB): {AGB_kg:.2f} kg")
print(f"Estimated Carbon Stored: {carbon_kg:.2f} kg")
print(f"Estimated Tree Age: {tree_age_years:.1f} years")                  

