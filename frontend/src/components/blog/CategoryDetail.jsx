import React, { useEffect, useState } from 'react'
import CategoryApi from "../../api/blog/CategoryApi";
import PostApi from '../../api/blog/PostApi';
import { useParams } from 'react-router-dom';

const CategoryDetail = () => {
  const [category, setCategory] = useState({})
  const [categoryError, setCategoryError] = useState("")
  const [posts, setPosts] = useState([])
  const [postError, setPostError] = useState("")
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
      .then(res => setPosts(res.data))
      .catch(err => setPostError(err))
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
    </>
  )  
}

export default CategoryDetail