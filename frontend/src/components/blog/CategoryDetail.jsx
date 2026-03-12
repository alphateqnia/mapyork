import React, { useEffect, useState } from 'react'
import CategoryApi from "../../api/blog/CategoryApi";
import PostApi from '../../api/blog/PostApi';
import { useParams } from 'react-router-dom';

const CategoryDetail = () => {
  const [category, setCategory] = useState({})
  const [categoryError, setCategoryError] = useState("")
  const [posts, setPosts] = useState([])
  const [postsError, setPostsError] = useState("")
  const {categoryLink} = useParams()

  let getCategoryData = () => {
    CategoryApi.getCategory(categoryLink)
      .then(response => {
        setCategory(response.data)
        console.log(`category: ${Object(category)}`)
      })
      .catch(err => setCategoryError(err))
  }

  let getCategoryPosts = function(){
    PostApi.getPostsInCategory(categoryLink)
      .then(res => {
        console.log(`# of posts: ${res.data.length}`)
        if(res.data.length > 0){
          setPosts(res.data)
        }else {
          setPostsError("No posts have been published yet.")
        }
      })
      .catch(err => setPostsError(`There are no posts in this category.`))
  }

  useEffect(() => {
    getCategoryData()
    getCategoryPosts()
  },[])

  return (
    <>
      {category ? (
        <>
          <div>
            <h1> {category.name} </h1>
            <p> {category.desc}</p>
          </div>
        </>
      ):(
        <>
          <h3 className='text-red-500'> {categoryError}</h3>
        </>
      )}

      {posts.length > 0 ?(
        <>
          <p>List of posts in {categoryLink} category: {posts.length}</p>
          <ul className='text-left my-3'>
          {posts.map(post => (
            <li key={post.link}>
              <a href={`${categoryLink}/${post.link}`}>{post.title}</a>
            </li>
          ))}
          </ul>
        </>
      ):(
        <>
          <p> {postsError} </p>
        </>
      )}
    </>
  )  
}

export default CategoryDetail