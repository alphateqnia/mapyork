import React, { useEffect, useState } from 'react'
import PostApi from "../../api/blog/PostApi";
import CategoryApi from "../../api/blog/CategoryApi";
import { useParams } from 'react-router-dom';
import parse from 'html-react-parser'


const PostDetail = () => {
  const [post, setPost] = useState('')
  const [postError, setPostError] = useState("")
  const {categoryLink, postLink} = useParams()

  let getPostData = () => {
    if(postLink){
      PostApi.getPost(postLink)
        .then(response => setPost(response.data))
        .catch(err => setPostError("Sorry, no matching post could be found."))
    }else {
      setPostError("A post with this link does not exist")
    }
  }

  useEffect(() => {
    getPostData()
  }, [])

  return (
    <div className='px-3'>
      {post ? (
        <>
          <h3 className='text-center font-semibold mb-3'> {post.title}</h3>
          <div className="text-left">
            {parse(post.body)}
          </div>
        </>
      ):(
        <>
          <p> {postError} </p>
        </>
      )}
    </div>
  )
}

export default PostDetail