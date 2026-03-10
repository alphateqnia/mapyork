import React, {useState, useEffect} from 'react'
import PostApi from "../../api/blog/PostApi";
import CategoryApi from "../../api/blog/CategoryApi";

const BlogHome = () => {
  const [categories, setCategories] = useState([])
  const [categoriesError, setCategoriesError] = useState("")
  const [posts, setPosts] = useState([])
  const [postsError, setPostsError] = useState("")

  useEffect(() => {
    CategoryApi.getAllCategories()
      .then(response => setCategories(response.data))
      .catch(err => setCategoriesError(err))

    PostApi.getAllPosts()
      .then(res => setPosts(res.data))
      .catch(err => setPostsError(err))
    
  }, [])
  return (
    <>
      <div>
        {categories.length > 0 ?(
          <>
            {categories.map((category) => (
              <p><a href={`blog/${category.link}`} key={category.link} className="">{category.name}</a></p>
            ))}
          </>
        ):(
          <>
            <p> There are no blog categories.</p>
            <p> {categoriesError} </p>
          </>
        )}
      </div>
    </>
  )
}

export default BlogHome