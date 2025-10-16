# a="jahnavi"                  #integer
# print(type(a))


# a={'janu','b','c',10}
# print(a)                     #set


# set={'manju','visali','janu','sneha'}
# for i in set:                                 #set2
#     print(set)
#     break


# list1='jahnavi'                           #string
# for i in list1:
#     print(i)
# for j in range(len(list1)):
#     print(j)
#     print(list1[j])


# list2={1:86,2:29,3:56}
# for i in list2:
#     print(i)                           #dictionary
#     print(list2)
# <!-- {% extends 'restaurant_app/base.html' %}

# {% block content %}
# <h2>Restaurant List</h2>
# <a href="{% url 'restaurant_create' %}" class="btn btn-success mb-3">Add New</a>

# <table class="table table-bordered">
#     <thead>
#         <tr>
#             <th>Name</th>
#             <th>Location</th>
#             <th>Cuisine</th>
#             <th>Phone</th>
#             <th>Actions</th>
#         </tr>
#     </thead>
#     <tbody>
#         {% for restaurant in restaurants %}
#         <tr>
#             <td>{{ restaurant.name }}</td>
#             <td>{{ restaurant.location }}</td>
#             <td>{{ restaurant.cuisine }}</td>
#             <td>{{ restaurant.phone }}</td>
#             <td>
#                 <a href="{% url 'restaurant_update' restaurant.id %}" class="btn btn-primary btn-sm">Edit</a>

#                 Delete Button (Bootstrap Modal Trigger)
#                 <button type="button" class="btn btn-danger btn-sm" data-bs-toggle="modal" data-bs-target="#deleteModal{{ restaurant.id }}">
#                   Delete
#                 </button>

#                 <!-- Modal
#                 <div class="modal fade" id="deleteModal{{ restaurant.id }}" tabindex="-1">
#                   <div class="modal-dialog">
#                     <form method="post" action="{% url 'restaurant_delete' restaurant.id %}">
#                       {% csrf_token %}
#                       <div class="modal-content">
#                         <div class="modal-header">
#                           <h5 class="modal-title">Delete {{ restaurant.name }}?</h5>
#                           <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
#                         </div>
#                         <div class="modal-body">
#                           Are you sure you want to delete this restaurant?
#                         </div>
#                         <div class="modal-footer">
#                           <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
#                           <button type="submit" class="btn btn-danger">Delete</button>
#                         </div>
#                       </div>
#                     </form>
#                   </div>
#                 </div>

#             </td>
#         </tr>
#         {% endfor %}
#     </tbody>
# </table>
# {% endblock %} --> -->