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
        {categories.length > 0 ? (
          <>
          <h3 className="text-center mb-3"> Blog Categories</h3>
          <div className='grid grid-cols-2 gap-1'>
            {categories.map((category) => (
              <div key={category.link} className='bg-gray-300 rounded p-3'>
                <h3 className='text-center'>
                  <a href={`blog/${category.link}`} className="">
                    {category.name}
                  </a>
                </h3>
                <p>
                  {category.desc}
                </p>
              </div>
            ))}
          </div>
          </>
        ):(
          <>
            <p> {categoriesError} </p>
          </>
        )}
    </>
  )
}

export default BlogHome