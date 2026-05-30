from src.framework.routing.route import Route

Route.group('api', lambda: [
    Route.get('posts', 'PostController@index'),
    Route.post('posts', 'PostController@store'),
    Route.get('posts/<int:id>', 'PostController@show'),
    Route.put('posts/<int:id>', 'PostController@update'),
    Route.delete('posts/<int:id>', 'PostController@destroy'),
    Route.get('categories', 'CategoryController@index'),
    Route.put('users/<int:id>', 'UserController@update'),
    Route.delete('users/<int:id>', 'UserController@destroy'),
])
