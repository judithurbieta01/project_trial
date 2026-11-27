from final_project.city import City
from final_project.host import Host
from final_project.place import Place

c = City("Barcelona")
p = Place(1, 101)
h = Host(101, "Maria")
h.greet()
print(f"City: {c.name}, Place: {p.place_id}")