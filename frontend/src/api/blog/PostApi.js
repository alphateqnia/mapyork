import Axios from "..";

class PostApi {
    // Handles all HTTP CRUD calls against the /posts/ API endpoint

    static getPost(postLink){
        return Axios.get(`blog/posts/${postLink}/`)
    }

    static getAllPosts(){
        return Axios.get(`blog/posts/`)
    }

    static getPostsInCategory(categoryLink){
        return Axios.get(`blog/posts?category__link=${categoryLink}`)
    }
    

}

export default PostApi