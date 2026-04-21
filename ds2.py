#set
fav_movie = {"anuja","anjita"}
print(fav_movie)

person = {
	"name":"anuja",
	"age":21,
	"city":"pokhara",
	"email":"anujatiwari22@gmail.com",
	"hobbies":["cooking","coding"],

}
print(person)
print(person["name"])
print(person["city"])
print(person["hobbies"][0])
person["name"]="hari"
print(person)
print(person.get("name")) 
print(person.get("email"))
print(person.get("age"))
print(person.keys())
print(person.values())



