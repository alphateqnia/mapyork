import Axios from "..";

class PostApi {
    // Handles all HTTP CRUD calls against the /posts/ API endpoint

    static getPost(postUrl){
        return Axios.get(`posts/${postUrl}/`)
    }

    static getPostsInCategory(categoryUrl){
        return Axios.get(`posts?category__url=${categoryUrl}`)
    }

}

export default PostApi