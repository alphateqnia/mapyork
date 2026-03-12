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
      .then(response => {
        console.log(`categories response:${response.data.length}`)
        setCategories(response.data)
      })
      .catch(err => setCategoriesError(`There are no blog categories.`))

    PostApi.getAllPosts()
      .then(res => setPosts(res.data))
      .catch(err => setPostsError(err))
    
  }, [])
  
  return (
    <>
      <div>
        {categories.length > 0 ? (
          <div className='text-left'>
            <h3 className="text-center"> Blog Categories</h3>
            {categories.map((category) => (
              <p key={category.link}>
                <a href={`blog/${category.link}`} className="">
                  {category.name}
                </a>
              </p>
            ))}
          </div>
        ):(
          <>
            <p> {categoriesError} </p>
          </>
        )}
      </div>
    </>
  )
}

export default BlogHome